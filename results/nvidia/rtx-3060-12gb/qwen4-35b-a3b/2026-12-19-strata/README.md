# RTX 3060 12 GB: Qwen4-35B-A3B Compact at 64K context

**PHX-PERF-002 | 2026-12-19 | Operator-observed experimental qualification**

A single consumer RTX 3060 completed a 58,095-token synthetic input and generated 256 tokens at **56.9 decode tokens/s**, with **1,924.6 prefill tokens/s**, at a 65,536-token context allocation. The separate 58,091-token retrieval request returned all three expected markers. The allocated context was not completely filled by these tests. This is not a coding-quality or production qualification.

## Platform

| Component | Observed configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 3060, 12,288 MiB; compute capability 8.6 |
| CPU | Ryzen 7 7745HX, 8 cores / 16 threads (recorded hardware profile) |
| RAM | 64 GB installed DDR5; approximately 60 GiB OS-visible |
| OS / kernel | Debian 13.8 / 6.12.113+deb13-amd64 (historical hardware profile) |
| NVIDIA driver / reported CUDA compatibility | 590.48.01 / 13.1 |
| Model | Qwen4-35B-A3B Compact, native Q4S experts and PLE Q4 |
| CLI / engine | Strata 0.2.35 / 0.1.84 CUDA13 |

[Hardware profile](../../../../../hardware/nvidia/rtx-3060-12gb/README.md)

## Context scaling

Each short throughput median uses three requests with 53 input tokens and 256 completion tokens, temperature 0. Long retrieval and sustained generation use separate synthetic inventory fixtures. The reported cached input tokens were zero on the long requests.

| Metric | 8K | 16K | 32K | 64K |
|---|---:|---:|---:|---:|
| Configured context | 8192 | 16384 | 32768 | 65536 |
| Short decode median (tok/s) | 60.3 | 60.5 | 59.3 | 59.8 |
| Short prefill median (tok/s) | 143.6 | 143.9 | 141.7 | 142.1 |
| Retrieval input tokens | — | 14597 | 29091 | 58091 |
| Retrieval prefill (tok/s) | — | 1944.0 | 1937.2 | 1938.5 |
| Retrieval decode (tok/s, 24 generated tokens) | — | 54.5 | 64.5 | 63.5 |
| Long performance input tokens | — | — | 29095 | 58095 |
| Long performance output tokens | — | — | 256 | 256 |
| Long performance prefill (tok/s) | — | — | 1941.8 | 1924.6 |
| Long performance decode (tok/s) | — | — | 58.9 | 56.9 |
| Initial GPU expert cache (GiB) | 7.85 | 7.75 | 7.73 | 7.68 |
| Min sampled free VRAM (MiB) | — | 526 | 526 | 526 |
| Peak sampled GPU temperature (°C) | — | 49 | 57 | 64 |
| Overall qualification | FAIL: JSON format | PASS | PASS | PASS |

Eightfold configured context increase resulted in a 0.83% reduction in the short-prompt median from 8K to 64K. This does not imply zero regression on arbitrary long workloads. At 64K, long sustained decode was 56.9 tok/s, compared with its short-prompt median of 59.8 tok/s. The long performance prompt completed in 34.7156s end-to-end (30.185s reported prefill, 4.5013s reported generation). This is a single long performance execution per tested allocation, not a distribution of sustained long-run performance.

[Machine-readable summary CSV](summary.csv)

```mermaid
flowchart LR
  A["8K · 60.3 tok/s"] --> B["16K · 60.5 tok/s"]
  B --> C["32K · 59.3 tok/s"]
  C --> D["64K · 59.8 tok/s"]
  D --> E["58,095 input / 256 output · 56.9 tok/s"]
```

Diagram: short-prompt median decode at each configured allocation, followed by the distinct long 64K performance request.

## Memory behavior

At 64K, the log reports native experts mapped from an 11.34 GiB Q4S arena with an initial 7.68 GiB GPU expert cache. Initially 16,384 KV cells occupied 0.20 GiB; during long input, elastic KV grew to 65,536 cells / 0.66 GiB, releasing 425 expert slots and relocating 151 hotter experts. 6,262 of 6,687 slots held experts afterward. PLE Q4 was active with 160,003,086 rows; direct reads were selected. Peak sampled VRAM usage was 11,383 MiB, minimum sampled free VRAM 526 MiB, peak temperature 64°C over 213 GPU telemetry samples. Driver reservations mean nominal VRAM need not equal used plus free. The modest headroom warrants longer stability trials.

## Reproduction details

Pinned original container: `ghcr.io/niko1221/strata:0.2.35-cuda12`, image ID `sha256:f350e8e290e08e38d7f708bcc0630c253dcd051635ef87cf548545acaab15a69`. Native installation selected and downloaded CUDA13 engine 0.1.84; installer reported signature/file verification. Effective engine SHA-256:

```text
7c5119e9249e8e82b34abb80c0e74fbb30a999606563467ab7469010c331b48c
```

Native model artifacts:

| File | SHA-256 |
|---|---|
| Compact.gguf (prepared) | `3e3b24e2e679f1eb4bd28c5b5a7a4c6ff3c67d33ccc5a43dbbc2014d5ad12ab0` |
| Qwen4-35B-A3B-Compact.strata | `8719b8a8062958b26345759020c6f72317ef1a1acd83df2387ca032cf226cbf7` |
| Qwen4-35B-A3B-PLE-Q4.gguf | `2d98fe1c307fa80497dfc5e10ac47afddee0154a210f420431fe51831cda2c60` |
| Qwen4-35B-A3B-Vision.strata | `950cf1924f70cc7022d77a8608e2530441c877c4668095571392ded39f2005b0` |

Native expert file: 15,262,613,504 bytes; PLE Q4: 11,520,226,288 bytes; prepared Compact.gguf: 3,586,473,984 bytes. Native install data footprint approximately 31 GiB. Vision was downloaded but not tested. An earlier transfer from another platform had a smaller Compact file with a different hash; same model name is not proof of identical model revision.

Requested launch settings (data location is environment-specific; substitute local native install):

```bash
strata launch \
  --family qwen4-35b-a3b --model Compact \
  --backend nvidia --gpu 0 --context 65536 \
  --kv int8 --parallel 1 --vision off --mtp off \
  --drafting off --effort off --loop off --ple q4 \
  --set prefill=4096 --tune skip --access local \
  --port 8080 --no-tui
```

Use an isolated service; no externally exposed port is required. The engine actually recorded `--spec 2` and API timings reported draft activity despite requested MTP/drafting off; the plan text also reported an MTP sidecar setting inconsistent with the request. Effective speculation mechanism is unresolved; do not label the result as a verified no-speculation control.

### Synthetic long workload

The 32K/64K tests used 1000/2000 inventory rows respectively. The following reproduces the synthetic user prompt construction, without private data. Retrieval and generation prompts intentionally start with different prefixes; server reported no cached input tokens.

```python
def inventory(prefix, rows):
    lines = [
        prefix,
        "Verification_START=PHX-7A91",
        "Inventory records follow.",
    ]
    for i in range(rows):
        if i == rows // 2:
            lines.append("Verification_MIDDLE=PHX-4C82")
        lines.append(
            f"record {i:04d} node host-{i:04d} "
            f"service storage status healthy owner phoenix "
            f"checksum {i:04d}-verified."
        )
    lines.append("Verification_END=PHX-9D63")
    return "\n".join(lines)

rows = 2000  # 1000 for 32K
retrieval_prompt = inventory("Retrieval exercise Alpha.", rows) + (
    "\nRetrieve Verification START, MIDDLE and END. "
    "Return only their values in that order, "
    "separated by a vertical bar."
)
generation_prompt = inventory("Performance exercise Beta.", rows) + (
    "\nUsing the inventory above, provide a detailed "
    "technical report about monitoring, operational "
    "risks, consistency validation and storage "
    "infrastructure recommendations. Explain each "
    "recommendation in depth."
)
```

Use temperature 0, non-streaming, completion limits 64 (retrieval) and 256 (generation). Retrieval expected exact output: `PHX-7A91|PHX-4C82|PHX-9D63`. All three markers recovered at 16K, 32K and 64K. The 16K fixture used 500 rows and slightly different prompt framing.

Short performance requests, i=1,2,3:

```text
Trial {i}. Write a detailed technical explanation of Linux virtual memory, page tables, memory allocation, swap, and virtual-to-physical address translation.
```

## Failures and boundaries

- Importing a prepared model layout between hosts failed startup and preparation; one named Compact selection returned success but identified the wrong family. Native download and explicit family selection solved these issues. The native artifact was not identical to the imported one.
- 8K original JSON instruction returned correct data in Markdown fences and failed strict parsing. Explicit system-level instructions forbidding fences produced raw JSON at 16K, 32K and 64K. No output repair was applied. This is a bounded mitigation, not general schema or tool-call correctness.
- Initial 64K attempt was interrupted by terminal session loss before long tests. A clean detached rerun passed; the interrupted run was not promoted to PASS.
- All final model hashes remained unchanged. No production endpoint change. No independent replication, raw private logs or model weights are distributed.

## Interpretation and next steps

The historical llama.cpp reference on the same GPU measured 266.5851 prefill / 51.9978 decode tok/s at 64K allocated context with a 12,302-token input, using a different UD-Q3_K_XL representation and prompt. Comparing those figures to this report is descriptive only: neither a matched workload nor an engine-only A/B. **Keep this result separate from the historical short-workload leaderboard.**

Future work: matched frozen prompt and sampling controls, functional coding tests with isolated automated execution, structured output/tool use, longer repeated generations and memory/stability qualification, effective drafting reconciliation. The 64K allocation and tested 58K input are qualified; full coding quality remains unproven.

**Evidence before announcement. Progress over perfection.**
