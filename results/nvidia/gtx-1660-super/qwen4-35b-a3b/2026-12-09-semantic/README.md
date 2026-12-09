# GTX 1660 SUPER: semantic parity and repeatability
Date: 2026-12-09. Status: PASS for the bounded revised fixture suite; not production qualification.

## Platform and method
Dell Precision 5820, Xeon W-2225 (4C/8T), 512 GiB ECC DDR4 installed, 503 GiB visible, GTX 1660 SUPER 6 GiB, PCIe Gen3 x16, Debian 13, NVIDIA 550.163.01, custom CUDA 12.4 builds. Qwen4-35B-A3B-UD-Q3_K_XL, llama.cpp b12977 and Strata 0.1.78 (prepared trunk, compatibility conversions, local printf fix). Context allocation 4096, greedy, output limit 128, native EOS enabled, FP16 KV, no speculative drafts. Strata uses fresh processes, direct PLE reads, 1177 expert-cache slots, AVX2 CPU experts and THP disabled for the expert arena. llama.cpp uses one persistent server per suite, CPU-MoE, 99 GPU layers, 8 threads, batch 512/256, temperature 0, seed 42, cache_prompt false. Frozen token IDs and unchanged strict scorer: whitespace trim for text, strict JSON parsing and typed equality for structured responses. Twelve distinct synthetic tasks cover arithmetic, logic, extraction, commands/configuration and JSON. No commands were executed as a result of model responses.

## Results
| Engine | Original strict score | Revised strict score | Revised mean decode tok/s | Peak VRAM MiB |
|---|---:|---:|---:|---:|
| llama.cpp CPU-MoE | 8/12 | 12/12 | 17.857 | 2858 |
| Strata deterministic | 8/12 | 12/12 | 17.246 | 5212 |
| Strata adaptive | 8/12 | 12/12 | 25.398 | 5212 |

Original three-way answer-text parity 12/12; four shared failures were Markdown wrappers, not wrong underlying answers by manual inspection. Added 33 tokens to the system prompt without changing tasks or scorer:

> Return only the requested answer in its requested format. Do not use Markdown, backticks, code fences, bold formatting, headings, explanations, or surrounding commentary.

Revised three-way exact answer and token parity 12/12, including EOS; 79 generated tokens per suite; 36/36 strict passes, 6/6 JSON tests. No regression. Adaptive mean decode +42.2% vs llama.cpp and +47.3% vs deterministic; observational only because engine timing definitions and process lifecycles differ. Adaptive mean TTFT 1332.81 ms versus deterministic 1666.53 ms; llama.cpp mean non-streaming wall time 2.062 s is not TTFT.

## Repeatability (ZC-SEM-004)
Three additional adaptive suites, fresh container per request, same prompt IDs/settings/scorer.
| Round | Strict passes | Exact token matches vs revised adaptive reference | Mean decode tok/s | Mean TTFT ms |
|---|---:|---:|---:|---:|
| 1 | 12/12 | 12/12 | 25.376 | 1327.025 |
| 2 | 12/12 | 12/12 | 25.291 | 1328.892 |
| 3 | 12/12 | 12/12 | 25.547 | 1332.842 |
| Total/mean | 36/36 | 36/36 | 25.404 | 1329.586 |

All 12 fixtures had identical tokens across all four adaptive runs including reference. 36/36 EOS terminations, zero post-EOS tokens, 6/6 JSON correct, zero runtime failures. Peak GPU 63 C, CPU 70 C, GPU 94.34 W, VRAM 5212 MiB, minimum available RAM 481.824 GiB. 360/362 GPU-active samples at Gen3 x16; two exceptions unclassified, no matching kernel errors. Checksums passed, exit 0. Across nine full suites: 108 requests, 96 strict passes, 12 pre-remediation format failures, 72/72 revised passes, zero runtime failures. Twelve distinct questions, not 108 independent questions.

## EOS lesson
Strata CLI stop_eos defaults false; --stop-eos enables native termination with default IDs 248044/248046. A deterministic arithmetic pilot emitted correct answer plus EOS, then 28 extra tokens (32 total). Adding only --stop-eos preserved the initial four tokens and eliminated post-EOS generation (87.5% fewer tokens; decode 1511.9 to 234.9 ms, single pilot). Fixed-length performance results remain separate: EOS disabled intentionally for throughput, enabled for semantic workloads.

## Scope and limitations
Operator-observed host-local evidence; no independent reproduction or raw private logs supplied. Earlier 128-token adaptive benchmark had variable token sequences; short-fixture parity does not establish universal determinism. Strata uses prepared weights, not identical numerical arithmetic. No actual tool execution, unseen tasks, concurrent/persistent Strata service, long-context accuracy, sustained thermal qualification or V100 testing demonstrated. PLE and huge-page optimizations remain open. GPU power is not whole-system energy. See [prior fixed-length baseline](../2026-12-09/README.md). No private host identifiers, network topology, credentials or model weights published.
