# BENCH-005H — Shared-context retrieval qualification

2026-12-05. Single Tesla P40, Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. llama.cpp Q3 128K vs Strata Compact 8K (terminal 0.2.28, engine 0.1.75 (fourth version component: 1)). Nine requests each: synthetic asset records (25/75/150 distractors), unique seeded target at 5%, 50%, 95% record positions, exact asset/code/revision validation, JSON object mode, temperature 0, reasoning off, max output 256.

| Tier | llama.cpp prompt tokens | Strata prompt tokens | llama.cpp mean prefill tok/s | Strata mean prefill tok/s | llama.cpp mean wall s | Strata mean wall s |
|---|---:|---:|---:|---:|---:|---:|
| Short | 999 | 1066 | 533.801 | 128.700 | 2.757 | 9.116 |
| Medium | 2749 | 2816 | 571.710 | 133.667 | 5.693 | 21.910 |
| Extended | 5374 | 5441 | 566.635 | 132.933 | 10.427 | 41.782 |

All positions and tiers 3/3 for each engine, 18/18 combined. llama.cpp reported 0 cached tokens first request and 31 on subsequent requests; Strata 0 throughout. Native decode observed llama.cpp 39.63–41.01 tok/s, Strata 44.1–45.8. Mean prefill advantage 4.15–4.28x in this workload. Extended wall latency difference 31.355 s. Exit 0, baseline restored healthy.

Interpretation: prefill difference is consistent with earlier agent latency gap; not proof of sole cause or an engine-only comparison (formats, configured contexts, token counts, cache and timing definitions differ). Exact-match synthetic retrieval is not general long-context reasoning qualification; only tested up to 5441 prompt tokens. Next run longer tiers on existing 128K baseline before considering larger Strata deployment. Record actual usage, no context overflow, retrieval accuracy, position, cache, and latency.
