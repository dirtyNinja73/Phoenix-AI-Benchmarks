# Tesla P40: Qwen4-35B-A3B Cloudroom 4-bit, 64K qualification
2026-12-08. Operator-observed summary; not independently reproduced. Distinct model and CPU revision from December 4 report; not a matched CPU or quantization A/B.

## Reproduction profile
Ryzen 7 5800X (8C/16T), 64 GB nominal RAM, 62 GiB OS-visible; Tesla P40 24 GB nominal, 23040 MiB reported; NVIDIA driver 580.178.04. llama.cpp b12977 commit 1579b0254, pinned image ghcr.io/ggml-org/llama.cpp@sha256:e401af28fa80f68225d6190cec7e7d4c2743bb14cbfa0ec201a36abf12a4a620.
Model: davidondrej/Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF revision ba448e06faf270681ed5a08e27c64b6c002b9543; Qwen4-35B-A3B-Cloudroom-4bit.gguf; SHA256 2c198bb2af032a8a4522c1e907b338c327d6f0eb63ab03d3d776f8a869e45859. File stat 31432015456 bytes; server metadata size differs, use checksum for identity.
Settings: mmap, lazy on, tensor override per_layer_token_embd=CPU, -ngl 999, flash attention on, Q8_0 K/V, one parallel slot, batch 512, microbatch 128, reasoning off, speculative decoding none. Context varied; exact tensor placement not independently established. No weights distributed.

## Results
| Allocation | Actual prompt tokens | Prefill tok/s | Decode tok/s | Peak VRAM MiB (run) |
|---:|---:|---:|---:|---:|
|8192|2077|556.491|39.647|19049*|
|8192|4117|558.810|38.577|19049*|
|8192|7721|544.261|37.172|19049*|
|16384|8202|290.646|16.432|19189|
|16384|12316|524.097|36.334|19189|
|16384|15376|508.812|35.553|19189|
|32768|16396|503.686|35.081|19445|
|32768|24590|466.604|33.039|19445|
|32768|30744|441.317|31.806|19445|
|65536|32781|443.687|30.800|19957|
|65536|49170|387.230|28.283|19957|
|65536|61445|353.332|26.225|19957|

*8K VRAM from separate five-run short-prompt benchmark: 76 input, 512 output, mean decode 40.972, prefill 247.987, wall 12.784 s. Retrieval workloads are separate; no controlled cross-model ranking. Initial cold prefill slow; cause unconfirmed.

64K retest output 48 tokens each, wall 75.441 / 128.767 / 175.877 s. Synthetic filler with three markers spread across prompt; schema constrains array of three strings, not values; independent exact ordered comparison. 8K initial JSON failed due to fences despite correct markers; prompt-only and schema remediation each 3/3. 16K and 32K each 3/3; both 64K attempts combined 18/18 markers, 6/6 strict JSON responses, zero prompt reuse, finish stop. 65536 is allocated context, not demonstrated input length.

## Repeatability and failures
Original 64K actual inputs 32784 / 49172 / 61480, decode 31.213 / 28.323 / 26.300; peak VRAM 19961 MiB, minimum free 2946 MiB, peak 51 C, peak GPU power 165.98 W. Two real swap-out intervals; no swap-in. Occupied swap grew 256 KiB. Original operational gate failed and rollback succeeded. Cause/process unconfirmed.
Retest kernel counters pswpin 0→0, pswpout 12→12; 442/442 valid GPU samples, min free 2950 MiB, peak 51 C, mean utilization 87.48%, peak GPU power 165.24 W. No new swap; occupied swap is separate from activity. Retest used explicit zero-new-swap criterion and >=2048 MiB free / <70 C. CSV parser failed on unit-bearing headers; offline normalization recovered complete telemetry. Separate image-reference validation false negative resolved via archived/current Docker RepoDigests and image IDs. Original FAIL records preserved. Historical PASS then separate live promotion PASS: 70 input/26 output, 39.718 decode, 219.789 prefill, correct two-code JSON, cache zero, no new swap, peak 19937 MiB and min free 2970 MiB, peak 34 C and 124.77 W, healthy endpoint. No service configuration or private identifiers published.

## Limitations
Summary-only operator evidence; no raw logs, prompts, internal paths, endpoints, machine identifiers or private topology distributed. No comprehensive reasoning/tool execution, concurrency, sustained service, reboot persistence, or Cloudroom 128K claim. GPU power is not whole-system power. No CPU speedup conclusion: model and workload differ from previous report. Hardware memory qualification is separate. MTP and CUDA KV optimization require independent compatible-runtime tests.

## Post-promotion observation

A subsequent operator inventory captured the qualified 64K container healthy after approximately one hour of uptime, with its model bind mount read-only and exact file size reconfirmed (31432015456 bytes). Original UD-Q3 split model retained separately. This is a point-in-time observation, not a continuous stability test or reboot qualification. No private paths or service endpoints published.
