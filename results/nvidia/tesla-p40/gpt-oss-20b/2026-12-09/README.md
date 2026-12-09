# GPT-OSS 20B on Tesla P40: GPU recovery and long-context regression

December 9, 2026. Operator-observed summary; no independent reproduction. Separate from Qwen4 leaderboard.

## Configuration
Tesla P40 (23040 MiB reported total), NVIDIA 580.178.04, Docker 29.10.1, Compose 5.8.1, Ollama 0.40.21, Hermes Agent v1.0.0. Local GPT-OSS 20B model with 65536 configured context. Model digest unchanged between tests. CUDA 13 backend in this image skipped compute capability 6.1; CUDA 12 backend discovered and executed on P40. No driver change. Competing inference workload stopped for exclusive GPU access.

## Recovery
CPU-only container lacked GPU device requests despite Compose declaring a GPU; running config hash and image reference differed from canonical. Both Compose GPU reservation styles passed disposable exact-image probes. Recreated only inference container using current pinned image, retained model storage and inventory. Canonical configuration promoted without restart. Exact drift-causing operation unknown.

## Cold native API pilot
88 input, 21 generated tokens; exact response and normal completion, 7/7 checks. All 25/25 layers offloaded, 100% reported GPU residency, 65536 allocation. Wall 4.586s, load 3.920s, API prefill 351.373 tok/s, API decode 51.436 tok/s (runner timing 48.99). Post-request 14099 MiB used, 8808 free, 28 C, 55.84 W; snapshots not peaks or whole-system power.

## Original agent regression harness

| Stage | Historical prompt tokens / seconds | CPU fallback prompt tokens / seconds | Restored GPU prompt tokens / seconds | GPU checks |
|---|---|---|---|---|
| CAL-100 | 4870 / 13.668 | 10186 / 175.693 | 10151 / 18.105 | 12/12 |
| CAL-300 | 13055 / 17.253 | 18421 / 362.392 | 18497 / 26.161 | 12/12 |
| D1 | 16069 / 22.899 | 15962 / 309.191 | 15947 / 23.440 | 13/13 |
| D2 | 32106 / 54.171 | timeout 600.089s | 31718 / 50.800 | 13/13 |
| D3 | 56197 / 136.076 | not run | 55367 / 117.943 | 13/13 |

GPU 63/63 original checks, 48 valid sampled full GPU placements, zero monitor errors, unexpected models or invalid samples. 237s wall; sum 236.449s vs historical 244.067s. Largest request 1199 synthetic records; exact JSON schema and five retrieval markers, normal completion, no returned tools/functions, target range passed. No live tool execution tested.

CPU completed 37/37 checks of 63 required; D2 timed out, backend eventually completed in 780.075s (32032 prompt / 278 generated; 45.51 prefill / 3.63 decode tok/s), but no validated client response. Do not count HTTP 200 after timeout as semantic pass. First three stages 847.276s CPU vs 67.706s GPU (~12.51x descriptive ratio). Historical estimated prompt overhead 777.5 tokens vs 5978 Olympus; adaptive workload sizes and output lengths differ. No matched GPU-only speedup or arbitrary-task 64K claim. Short native pilot is not comparable to long CPU D2 throughput.

## Reproduction guidance
Verify actual device requests, GPU architecture and loaded model placement, not configuration alone. Use same local model digest, unchanged harness/scoring, context allocation, fixed maintenance window and no competing workload; record request lengths, timeouts, residency and backend logs. Fail on silent CPU fallback. No raw private logs, credentials, topology, model weights or service configuration published. Local evidence checksums passed; summary CSV transcribed from operator output. Post-promotion reboot, independent backup and permanent workload allocation are not established by this benchmark.
