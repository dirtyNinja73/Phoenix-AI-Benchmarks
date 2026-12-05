"""Reconstructed BENCH-001; run against a local, isolated llama.cpp server."""
import argparse
import json
import statistics
import time
import urllib.request
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8081)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    base = f"http://127.0.0.1:{args.port}"
    def request(path, payload=None):
        data = json.dumps(payload).encode() if payload is not None else None
        with urllib.request.urlopen(urllib.request.Request(base + path, data=data, headers={"Content-Type":"application/json"}), timeout=180) as response:
            return json.load(response)
    model = request("/v1/models")["data"][0]
    if model.get("meta", {}).get("n_ctx") != 8192:
        raise SystemExit("Expected 8192 configured context")
    payload = {"model":model["id"],"messages":[{"role":"user","content":"Write a detailed technical explanation of how Linux process scheduling, virtual memory, filesystem caching, and GPU offloading interact during local large language model inference. Include numbered sections and practical examples. Continue for at least 400 words."}],"temperature":0,"seed":42,"cache_prompt":False,"stream":False,"max_tokens":512}
    (args.out/"request.json").write_text(json.dumps(payload,indent=2))
    runs=[]
    for i in range(6):
        start=time.monotonic()
        result=request("/v1/chat/completions",payload)
        wall=time.monotonic()-start
        (args.out/f"response-{i}.json").write_text(json.dumps(result,indent=2))
        timing=result["timings"]
        if result["usage"]["completion_tokens"] != 512 or result["choices"][0]["finish_reason"] != "length" or timing.get("cache_n") != 0:
            raise SystemExit("Unexpected output length, finish reason or cache state; inspect response")
        if i:
            runs.append({"prompt_tok_s":timing["prompt_per_second"],"generation_tok_s":timing["predicted_per_second"],"wall_seconds":wall})
        if i < 5:
            time.sleep(3)
    summary={k:statistics.mean(r[k] for r in runs) for k in runs[0]}
    (args.out/"summary.json").write_text(json.dumps({"runs":runs,"mean":summary},indent=2))
    print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    main()
