"""Basic publication checks; never a substitute for human review."""
import ipaddress
import re
import subprocess
from pathlib import Path

paths = subprocess.check_output(
    ["git", "ls-files", "-z"]
).decode().split("\0")
errors = []
blocked = {".gguf", ".safetensors", ".pem", ".key", ".p12", ".pfx", ".env"}
text_types = {".md", ".py", ".json", ".csv", ".txt", ".yaml", ".yml", ".toml", ".sh"}
for name in filter(None, paths):
    path = Path(name)
    if path.suffix.lower() in blocked or path.name == ".env":
        errors.append(f"Restricted file type: {name}")
        continue
    if path.suffix.lower() not in text_types:
        continue
    content = path.read_text(encoding="utf-8")
    for found in re.findall(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])", content):
        try:
            addr = ipaddress.ip_address(found)
        except ValueError:
            continue
        if addr.is_private and not (addr.is_loopback or addr.is_unspecified):
            errors.append(f"Potential private address in {name}")
            break
    if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", content):
        errors.append(f"Potential private key in {name}")
if errors:
    raise SystemExit("\n".join(errors))
print("Basic publication checks passed. Human privacy review remains required.")
