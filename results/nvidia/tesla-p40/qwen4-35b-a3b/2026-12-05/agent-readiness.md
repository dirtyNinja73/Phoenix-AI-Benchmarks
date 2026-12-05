# BENCH-005G — Agent readiness qualification

Date: 2026-12-05. Tesla P40, Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. llama.cpp Q3 128K vs Strata Compact 8K, terminal 0.2.28/engine 0.1.75.1. Both requested non-thinking mode. 39 measured requests per configuration: 10 original mock tool/direct-answer cases plus strict JSON, forced tool and synthetic tool-result tests, repeated three times; tool order shuffled deterministically. No real tools executed.

| Category | llama.cpp passes | Strata passes | llama.cpp mean s | Strata mean s |
|---|---:|---:|---:|---:|
| Automatic tools | 24/24 | 24/24 | 2.510 | 6.564 |
| Direct answers | 6/6 | 6/6 | 3.460 | 7.657 |
| Forced tool | 3/3 | 3/3 | 1.727 | 6.319 |
| Structured JSON | 3/3 | 0/3 | 1.463 | 2.756 |
| Tool result | 0/3 | 0/3 | 1.331 | 2.809 |
| Overall | 36/39 (92.31%) | 33/39 (84.62%) | 2.425 | 6.132 |

Both configurations require review; execution exited 0 and baseline restored healthy. Strata observed allocation 13903 MiB vs restored llama.cpp 21257 MiB (different contexts and quantizations). Strata mean request latency 2.53x llama.cpp. No causal engine-only claim: quantization, context, cache behavior and prefill differ.

Both engines returned correct values for injected mock GPU status (47 C, 9040 MiB free from 23040 minus 14000), but fenced JSON in Markdown on all three responses. The tool-result request did not include response_format; strict parsing correctly rejected the result. Strata returned syntactically valid JSON on all three subnet questions, but selected an incorrect network boundary (offset 32 rather than 0 for a /26 address in the first block); broadcast and host count correct. This is semantic rather than syntax failure. No inference engine defect established. Three repetitions of identical prompts measure repeatability, not broad accuracy.

Next: preserve original scores; replay failed requests with JSON response format on tool results, and test subnet reasoning on/off, with additional subnet examples before generalizing. Use deterministic subnet calculator tools and schema validation rather than trusting model arithmetic for operational decisions. Draft counters explicitly zero on shown Strata failures. Keep llama.cpp as current reference; Strata promising for memory-constrained deployment but not fully qualified for agent production.
