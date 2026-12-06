# Tesla P40 — Qwen4 Strata qualification and throughput (2026-12-05)

## Scope
Single Tesla P40 (Pascal SM 6.1; 23,040 MiB reported), Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. Secondary Quadro K620 excluded. Strata terminal 0.2.28/build 0.1.75 (fourth version component: 0), signed q4-lite CUDA 12 engine 0.1.75 (fourth version component: 1). llama.cpp server fingerprint b12977-1579b0254. Compact native representation, Q4 PLE, int8 KV, vision/loop off, parallel 1. MTP/drafting off requested, planner still displayed MTP on; actual drafting status not independently established.

## Results
| Metric | llama.cpp Q3_K_XL 128K | Strata Compact 8K |
|---|---:|---:|
| Mean wall tokens/s | 41.581 | 41.524 |
| Mean engine-reported decode tokens/s | 41.716 | 45.000 |
| Mean wall seconds | 12.313 | 12.330 |
| Wall tokens/s population SD | 0.039 | 0.002 |
| Measured requests | 5 | 5 |
| Prompt tokens | 78 | 78 |
| Completion tokens per request | 512 | 512 |
| Cached prompt tokens, measured requests | 74 | 0 reported |
| Observed VRAM MiB (snapshots) | 21,271 before benchmark | 13,903 after benchmark |

Wall throughput difference -0.14%; native reported decode +7.87%. Native timings may have different accounting boundaries and Strata reports rounded 45.0. The measured configuration comparison is not engine-only: different representations, context capacities and cache behavior. No quality equivalence or sustained thermal/energy claim. GPU temperature 51 C and power 68 W at Strata post-request snapshot, not workload mean. Earlier llama.cpp 8K snapshot 18,203 MiB vs Compact 8K 13,903 MiB (23.6% lower; different representation/cache).

## Per-run end-to-end throughput
| Run | llama.cpp | Strata |
|---|---:|---:|
| 1 | 41.509 | 41.521 |
| 2 | 41.592 | 41.526 |
| 3 | 41.608 | 41.524 |
| 4 | 41.621 | 41.521 |
| 5 | 41.576 | 41.526 |

## Reproduction
One warm-up excluded, five sequential nonstreaming OpenAI-compatible requests per configuration, temperature 0, max_tokens 512. Prompt: "Write a detailed Linux systems administration training guide covering CPU utilization, GPU monitoring, memory management, storage performance, network troubleshooting, container health checks, and system log analysis. Include practical examples and commands. Continue until the response token limit is reached. Do not include an introductory disclaimer." Divide server-reported completion tokens by client monotonic elapsed seconds. llama.cpp request chat_template_kwargs.enable_thinking=false; Strata reasoning_effort=off. All five requests per engine returned visible content and finish_reason=length; Strata reported zero reasoning tokens; llama.cpp reasoning token count not reported. No correctness grading of truncated training guides.

## Findings and failures
- Signed CUDA 12 runtime correctly selected and executed on SM 6.1. First smoke response 17+25 returned 42 in 0.645 s.
- Existing Q3_K_XL model rejected by Strata planner (exit 5); Compact, Balanced and UD-Q4_K_XL accepted at planning only. Only Compact executed.
- Initial throughput attempt exhausted 512 tokens in reasoning with empty visible content, 1,861 reasoning characters, finish_reason length. Non-thinking request qualification returned 42; harness repaired without service restart.
- Sequential engine swap restored original llama.cpp service, health OK and exit 0.
- Next: matched context and weights if supported, cold/warm cache separation, structured output, tools, long context, verified drafting A/B and sustained telemetry.

Evidence is a summary of operator-provided console output; raw responses and telemetry are not published in this report. No independent reproduction claimed.

## Artifact and effective configuration provenance

- llama.cpp: Unsloth Qwen4-35B-A3B-UD-Q3_K_XL, split GGUF files `Qwen4-35B-A3B-UD-Q3_K_XL-00001-of-00002.gguf` (19,360,743,520 bytes) and `Qwen4-35B-A3B-UD-Q3_K_XL-00002-of-00002.gguf` (11,520,258,240 bytes); reported model alias `phoenix-qwen4-q3-128k`, context 131072, one slot, eight threads. Exact SHA-256 digests, upstream immutable revision, container image digest, offload layer count, batch/ubatch and KV precision for this run are unavailable in the published evidence.
- Strata: `Qwen4-35B-A3B-Compact.strata` and `Qwen4-35B-A3B-PLE-Q4.gguf`, catalog family `qwen4-35b-a3b`. Effective engine startup used `--serve --model [Compact.strata] --ple-gguf [PLE-Q4.gguf] --max-ctx 8192 --kv int8`. Plan selected Tesla P40 only, vision off, parallel 1, effort off, loop off, Q4 PLE, tuning skipped, local access. Later optimized startup logged 100% experts resident in VRAM and 10.7 GiB PLE locked in RAM. Exact artifact SHA-256, upstream revision, batch/ubatch and complete effective engine argument list for the original comparison are unavailable.
- No assertion of identical weights or quantization across engines. These missing fields prevent exact reproduction; the results are observational qualification evidence. The later MTP A/B runtime verification is documented in [BENCH-005K-A closure](mtp-context-runtime-closure.md).
