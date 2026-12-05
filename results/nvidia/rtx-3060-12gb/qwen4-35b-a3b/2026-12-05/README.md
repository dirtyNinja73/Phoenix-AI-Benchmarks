# RTX 3060 — Qwen4 throughput, December 5 2026

Status: short-prompt throughput qualified, operator-observed; no independent reproduction or production promotion. Protocol BENCH-001; operator run label BENCH-002-rtx3060-20261205-163256 (distinct from the existing BENCH-002 structured-output test).

## Configuration and procedure

- RTX 3060 12288 MiB, NVIDIA 590.48.01, driver CUDA compatibility 13.1; Debian 13 kernel 6.12.113+deb13-amd64. Ryzen 7 7745HX and 64 GB DDR5 from prior inventory; 60 GiB usable OS memory observed.
- Two GGUF shards labeled Qwen4-35B-A3B-UD-Q3_K_XL; both SHA-256 matched the P40 reference. Local checksums are not publisher authentication. API reports 56376690560 parameters and 30869995008 bytes; filename and reported parameter count differ; architecture identity not independently verified.
- Pinned llama.cpp 1.1.1-dev build 12977, commit 1579b0254; 8192 context, 24 GPU layers requested, CPU tensor override per_layer_token_embd=CPU, flash attention on, batch 512, microbatch 128, parallel 1, Jinja. Actual per-layer placement not independently verified.
- One warmup and five sequential measured runs, three-second pauses, fixed prompt, seed 42, temperature 0, no prompt cache, nonstreaming, 512 token limit. Sample GPU telemetry every second.
- All six responses: 68 prompt tokens, 512 completion tokens, zero cached tokens, finish reason length. Warmup excluded: 26.921 generation tok/s, 128.344 prefill tok/s.

## Results

| Run | Generation tok/s | Prefill tok/s | Wall s | Peak °C | Peak W |
|---|---:|---:|---:|---:|---:|
| 1 | 27.071 | 138.956 | 19.366 | 44 | 68.27 |
| 2 | 27.149 | 138.254 | 19.315 | 46 | 69.03 |
| 3 | 27.068 | 127.686 | 19.411 | 48 | 68.99 |
| 4 | 26.968 | 133.528 | 19.458 | 50 | 71.26 |
| 5 | 26.779 | 134.435 | 19.588 | 52 | 70.97 |

Mean generation 27.007 tok/s (sample SD 0.143, CV 0.53%); mean prefill 134.572 tok/s (SD 4.508); mean generation time 18.921 s; mean wall time 19.428 s (SD 0.104). Peak measured GPU memory 10759/12288 MiB, temperature 52°C, GPU power 71.26 W. Swap unused at each checkpoint; available RAM 56 GiB after benchmark. API healthy and infrastructure services passed post-test checks.

## Exploratory tuning

| GPU layers requested | Generation tok/s | Prefill tok/s | Sampled peak VRAM MiB |
|---:|---:|---:|---:|
| 12 | 19.674 | 91.762 | 5431 |
| 24 | 27.070 | 137.348 | 10759 |

Single exploratory samples, 24-layer warmup performed; 37.59% observed generation gain, not a controlled repeated A/B. Startup free VRAM was 1175 MiB and steady sample headroom 1529 MiB; do not extrapolate allocation linearly or assume more layers fit.

## Matched workload comparison

P40 baseline 41.734 generation tok/s, 243.474 prefill tok/s, 12.529 s wall time; RTX 3060 achieves 64.71% of P40 decode rate. P40 reported 23040 MiB addressable GPU RAM (24 GB nominal), 18203 MiB loaded; RTX 3060 has 12288 MiB. GPU layers requested 999 vs 24. Different CPUs, memory, GPU architectures and offloading make this a system-level comparison rather than a GPU-only A/B. No whole-system energy, long-context retrieval, sustained thermal, quality or production claim.

See [configuration](configuration.json), [summary](summary.json), [per-run CSV](results.csv), [hardware revision](../../../../../hardware/nvidia/rtx-3060-12gb/revisions/AMPERE3060-2TB-20261205.md) and [P40 report](../../../tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Use the existing [throughput harness](../../../../../benchmarks/throughput/bench_001.py) and configuration; raw host logs not distributed.
