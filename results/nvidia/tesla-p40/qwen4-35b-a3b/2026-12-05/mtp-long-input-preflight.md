# BENCH-005K-B — Long-input qualification preflight

Observed December 5–6, 2026 ET. Status: final retrieval qualification PASS; baseline restored. Historical preparation and interim notes below precede final evidence.

Replay all 15 BENCH-005H-LONG synthetic retrieval fixtures at their original input lengths (~16K, 32K, 64K, 96K, 120K; target at beginning/middle/end) in each of two Strata Compact 131072-context configurations: MTP off and on. Preserve original messages, temperature, response format and output limit; change only model ID and engine-specific reasoning control. Record message hashes, exact retrieval, reported input/output/cache token counts, native prefill/decode timings, end-to-end latency, drafting counters, GPU telemetry and host memory snapshots. The llama.cpp reference passed 15/15 and reported 973110 prompt tokens. Twenty-nine or fewer successful requests cannot establish 30/30 qualification. Actual input lengths and runtime context need verification; reported counts alone cannot establish absence of every kind of truncation.

Preparation produced a new harness and reused the qualified deployment runner with shared lock and restoration trap; syntax checks passed. Initial fixture check stopped before deployment because the original files were nested in the llama.cpp evidence subdirectory. A subsequent directory listing confirmed all 15 request/response/result triplets; baseline health was OK. At preflight, corrected path and full fixture integrity validation were supplied to the operator; subsequent execution confirmed both. No new performance or correctness result, hardware installation, or production promotion claimed. MTP off/on comparison is within the same Strata representation; cross-engine comparison remains confounded by model representation and cache behavior.

Existing 005K-A results are short-prompt runtime qualification only. Preserve pre-change hardware profile and capture model hashes and effective settings before any hardware swap.

## December 6 interim progress

At 00:46 ET the 131072-context Strata Compact run was observed in A1 MTP-off at the 120K-beginning test. The immediately preceding 96K-end request passed exact retrieval with 94691 reported input tokens (reference 94624), 38 output tokens, no cached tokens or drafts, native prefill 129.6 tok/s and decode 42.9 tok/s; wall time 731.324 s. Sampled GPU temperature 51°C, power 143 W, allocation 14515 MiB at 100% utilization. These are point observations, not full-phase telemetry or a 120K result. The owner reported an accidental Ctrl+C; last supplied process snapshot showed the run active, but final completion and baseline restoration had not yet been verified at that observation. Preserve the original CPU revision; no upgrade or MTP-on result claimed.

## December 6 final qualification — PASS

Completed at 03:37 ET; final audit at 04:40 ET. Ryzen 7 5700X, Tesla P40, 64 GB DDR4-2400, Strata 0.2.28 Compact, requested context 131072. Both phases passed 15/15 (30/30), exit code 0. Fixture validation passed and all positions were tested. Original llama.cpp container restored, healthy API confirmed, no active benchmark processes. No CPU upgrade or production promotion claimed.

| Tier | Input tokens | Prefill off/on tok/s | Decode off/on tok/s | Wall off/on seconds |
|---|---:|---:|---:|---:|
| 16K | 15941 | 133.367 / 129.233 | 44.8 / 50.667 | 120.387 / 124.133 |
| 32K | 31691 | 133.1 / 128.833 | 44.567 / 44.3 | 239.006 / 246.844 |
| 64K | 63191 | 131.333 / 126.933 | 43.733 / 47.333 | 482.138 / 498.753 |
| 96K | 94691 | 129.633 / 125.2 | 43.033 / 48.1 | 731.278 / 757.247 |
| 120K | 119191 | 128.367 / 123.933 | 42.5 / 47.6 | 929.514 / 962.658 |

Three requests per tier/phase; values are arithmetic means. MTP accepted 334/408 drafts (81.863%); off had zero drafts. Total reported prompt tokens 1948230. Summed request wall time approximately 7506.969 s off and 7768.905 s on (+3.49%); MTP improved decode at four tiers but slowed prefill at every tier. Prefer off for this prompt-heavy short-answer workload, not a universal recommendation. Retrieval accuracy is fixture-specific, not general model quality.

| GPU telemetry | MTP off | MTP on |
|---|---:|---:|
| Samples | 7498 | 7759 |
| Active samples (>=90% utilization) | 7486 | 7746 |
| Covered seconds | 7516.845 | 7778.441 |
| Excluded gaps / skipped samples | 0 / 0 | 0 / 0 |
| Temperature min / mean / max °C | 32 / 51.334 / 53 | 34 / 50.948 / 52 |
| Mean power W | 126.578 | 127.051 |
| Mean active power W | 126.704 | 127.17 |
| Peak power W | 188 | 187.27 |
| Peak VRAM MiB | 15235 | 16337 |
| Mean utilization % | 99.869 | 99.874 |
| Estimated GPU energy Wh | 264.322 | 274.536 |
| Host memory snapshots | 17 | 17 |

GPU energy integrates sampled power, excludes whole-system power, includes phase overhead. Total 538.858 Wh. At 120K checkpoints host available memory was approximately 46 GiB, with 768 KiB swap used. These are snapshots, not continuous RAM peak measurements. Engine log location files were empty; request-level drafting counters independently show MTP behavior. Final audit confirmed GPU idle temperature 34°C with restored llama.cpp loaded. Preserve this baseline and repeat matched tests after CPU swap, before NIC installation.

