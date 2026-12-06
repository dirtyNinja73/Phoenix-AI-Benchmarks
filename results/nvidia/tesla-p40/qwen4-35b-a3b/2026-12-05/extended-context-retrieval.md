# BENCH-005H-LONG — Extended-context retrieval qualification

Date: 2026-12-05. Single Tesla P40 (SM 6.1), Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. Existing llama.cpp Qwen4 Q3 128K deployment, configured 131072 context. Same seeded synthetic asset retrieval harness as BENCH-005H; 450/900/1800/2700/3400 distractor records, target at 5%, 50%, 95% record positions; exact asset/code/revision, JSON object mode, temperature 0, thinking off, 256 max output. 15 requests, actual prompt lengths from usage. No service switch.

| Tier | Prompt tokens | Retrieval | Mean prefill tok/s | Mean decode tok/s | Mean wall s |
|---|---:|---:|---:|---:|---:|
| 16K | 15874 | 3/3 | 514.497 | 37.535 | 31.915 |
| 32K | 31624 | 3/3 | 445.707 | 34.830 | 72.225 |
| 64K | 63124 | 3/3 | 348.904 | 31.033 | 182.552 |
| 96K | 94624 | 3/3 | 286.857 | 27.913 | 331.884 |
| 120K | 119124 | 3/3 | 251.737 | 26.068 | 475.287 |

15/15 exact matches, 973110 cumulative prompt tokens, 3281.590 seconds sum measured request time. Cached tokens 0 first request, 31 all subsequent requests. Largest prompt 90.88% of configured context. Prefill drops 51.1%, decode 30.6%, latency grows 14.89x between first and last tier. No observed middle-position failures in this synthetic test; not general reasoning or complete 128K qualification. Prompt usage matches expected generated length; direct server truncation logs not provided. Initial/final GPU snapshots 35/53 C, 51/60 W, 21257/21289 MiB allocation out of 23040; same llama-server PID; final 52 GiB system memory available, swap 768 KiB. These are snapshots not peaks/averages; telemetry CSV required for sustained thermals/energy. Exit 0, healthy API. No additional inference engine deployed.

Interpretation: large-context retrieval demonstrated on single Pascal GPU; prefer focused retrieval/context selection for interactive agents because latency scales substantially. Preserve this before-upgrade reference. Next: telemetry analysis, then MTP qualification and sustained generation. No claims about other hardware or exact 128K ceiling.
