# BENCH-005H-LONG — Sustained GPU telemetry

2026-12-05; single Tesla P40, Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. Existing llama.cpp Q3 128K, 15/15 successful synthetic retrieval requests, up to 119124 prompt tokens. 3269 P40 telemetry samples over 3281.658 s; full covered duration, zero excluded timestamp gaps (threshold 3 s). 973110 prompt and 570 completion tokens.

| Metric | Min | Mean | Median | P95 | Max |
|---|---:|---:|---:|---:|---:|
| Temperature C | 35 | 57.321 | 58 | 58 | 59 |
| Power W | 51.76 | 161.696 | 162.46 | 168.326 | 173.14 |
| VRAM MiB | 21257 | 21288.998 | 21289 | 21289 | 21295 |
| GPU utilization % | 0 | 99.724 | 100 | 100 | 100 |

3256/3269 samples >=90% utilization (99.60%); active mean power 161.934 W, active max temperature 59 C. Estimated GPU-only energy 147.418 Wh by trapezoidal integration of reported power; no whole-system or wall power measured. Peak allocation leaves 1745 MiB out of 23040 MiB reported capacity. Peak power 69.26% of configured 250 W limit. Aggregate prompt throughput per estimated GPU joule 1.834 tokens/J (includes all sampled overhead; prompt-heavy workload, not comparable to decode efficiency). No observed instability, all retrieval requests succeeded, API healthy. Clock/throttle-reason and ambient data absent; cannot rule out throttling or establish cooling performance relative to other configurations. Sampled peaks do not rule out between-sample excursions. This is sustained prefill-heavy thermal evidence, not a replacement for dedicated sustained decoding benchmark.

Next: confirm MTP availability and isolate drafting A/B on the same Strata model/context, then sustained decoding and pre/post hardware comparisons.
