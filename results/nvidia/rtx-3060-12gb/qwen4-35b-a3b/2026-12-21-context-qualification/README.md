# RTX 3060 12 GB — Qwen4 cache, CPU sharing and populated context qualification (2026-12-21)

Operator-supplied console summaries; no independent rerun. Engine sha256:af9b7016b42932dae96582d4b40e5c14efa0f46634e39e31d4db5bf5be8387cf, Qwen4-35B-A3B-UD-Q3_K_XL, NVIDIA driver 590.48.01 / CUDA 13.1 reported by nvidia-smi. No production promotion or leaderboard change.

## Recovery and CPU sharing

PHX-PERF-003D-D stopped before inference because EXPECTED_ID was not exported. R1 restored frozen inputs and exported the environment, completed exit 0 with qualified=true; planned six configurations, three rounds, 90 measured requests. Preserve the failed attempt separately. The supplied final verdict excerpt does not show all individual arms.

PHX-PERF-003D-E-B resource reconciliation: 90/90 strict qualification, 380 total host CPU telemetry samples. Original services unchanged; final kernel errors empty; GPU idle afterward.

| Arm | Strict passes | Reported decode tok/s | Wall s | Host CPU avg % | Host CPU peak % |
|---|---:|---:|---:|---:|---:|
| E2-S00 | 15/15 | 75.23 | 2.545 | 13.51 | 19.70 |
| E2-S25 | 15/15 | 75.31 | 2.408 | 32.30 | 51.31 |
| E2-S50 | 15/15 | 77.05 | 2.354 | 31.94 | 52.53 |
| E3-S00 | 15/15 | 78.67 | 2.407 | 13.65 | 20.87 |
| E3-S25 | 15/15 | 77.88 | 2.488 | 33.85 | 52.22 |
| E3-S50 | 15/15 | 80.32 | 2.243 | 32.40 | 52.24 |

CPU attribution uses request time windows, measures entire host, not process-specific utilization. Summary aggregation method not independently verified.

## F-B populated context ladder

One synthetic retrieval trial per configured size, ~75% actual prompt occupancy. Exact JSON, three of three retrievals, reasoning present, normal stop in every trial.

| Context | Actual input | Wall s | Peak sampled VRAM MiB | Minimum sampled free MiB | Peak sampled temperature C |
|---:|---:|---:|---:|---:|---:|
| 8192 | 6157 | 24.701 | 9207 | 2702 | 44 |
| 16384 | 12291 | 46.685 | 9427 | 2482 | 47 |
| 32768 | 24576 | 91.579 | 10001 | 1908 | 52 |
| 65536 | 49166 | 184.163 | 10883 | 1026 | 55 |

All four passed; 64K is a configured context with ~49K populated input, not a 64K actual prompt or production guarantee.

## F-C 32K near-capacity repeatability

Target 90% population, 1536 MiB minimum free VRAM, three independent trials.

| Trial | Actual input | Wall s | Peak VRAM MiB | Min free MiB | Peak temp C | Retrieval |
|---|---:|---:|---:|---:|---:|---|
| 1 | 29499 | 109.994 | 10003 | 1906 | 59 | 3/3 |
| 2 | 29496 | 108.934 | 10003 | 1906 | 57 | 3/3 |
| 3 | 29505 | 109.775 | 10003 | 1906 | 55 | 3/3 |

All three passed exact JSON, reasoning present, normal stop; services unchanged, kernel errors empty. F-D structured 32K qualification: two contexts passed, 10/10 strict, 4/4 mock policy, reasoning present 10/10, no actual tools. Services unchanged, kernel errors empty, qualified true, production_promotion false.

## Candidate configuration readback

32K, expert cache 6144 MiB, CPU share 0.50, mmap, full GPU-layer request with CPU MoE and per_layer_token_embd CPU override, batch 512, ubatch 128, one slot, eight threads, flash attention on, F16 K/V, Jinja, reasoning budget 512, reasoning on/deepseek format, fit off, embedded MTP draft depth 1. Candidate health/model catalog and isolated client synthetic inference passed (3 total/2 online/1 offline, normal stop, reasoning present). This is an integration smoke test, not production agent or native tool qualification.

Input checksums passed as reported; no full raw outputs or final evidence manifest independently examined. Sampled memory/thermal values are not continuous guarantees; no concurrency, long soak, arbitrary document reasoning or fault recovery claims. Keep previous findings and failures intact. No internal topology, credentials or raw conversation content published.
