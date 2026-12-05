# Pascal: A Second Life — Qwen4 on Tesla P40

**Test date:** 2026-12-04 · **Evidence:** operator-observed summaries, not independent reproduction.

A nominal 24 GB Pascal accelerator ran the supplied Qwen4-35B-A3B UD-Q3_K_XL GGUF with a CPU tensor override and demonstrated synthetic retrieval through 130034 actual input tokens. This is a hybrid CPU/GPU configuration, not a claim that all model weights fit in VRAM.

## Configuration

See [fixed hardware revision P40-5700X-20261204](../../../../../hardware/nvidia/tesla-p40/revisions/P40-5700X-20261204.md) (and [current platform profile](../../../../../hardware/nvidia/tesla-p40/README.md)) and [configuration](configuration.json). The server reported 56,376,690,560 parameters and 30,869,995,008 model bytes; the filename uses 35B-A3B. These reported values are not independent architecture verification. Both local split hashes are recorded; publisher authenticity was not verified.

## Results

| Test | Result |
|---|---|
| BENCH-001 short decode | 41.734 tok/s mean, five measured requests; prefill 243.474 tok/s |
| BENCH-002 unconstrained | Semantic 5/5, strict JSON 0/5 |
| BENCH-002B JSON mode | 5/5 correct and parseable |
| BENCH-003A–E retrieval | 75/75 requests, 225/225 exact markers |
| BENCH-004A initial and repeat | 8/8 native tool requests, including no-tool cases |
| BENCH-004B eight shuffled mock tools | 30/30; 24/24 exact tool selections/arguments, 6/6 direct answers |

No live tools executed. The native tool tests used short prompts on a 128K-configured server. Tool-result interpretation, multi-step workflows, authorization and production readiness are not established by these results.

### Context and VRAM

| Configured context | Largest observed input | Requests | Markers | Observed allocation MiB |
|---:|---:|---:|---:|---:|
| 8192 | 7190 | 15/15 | 45/45 | 18229 |
| 16384 | 15362 | 15/15 | 45/45 | 18431 |
| 32768 | 31752 | 15/15 | 45/45 | 18833 |
| 65536 | 64532 | 15/15 | 45/45 | 19651 |
| 131072 | 130034 | 15/15 | 45/45 | 21297 |

Allocation observations are sampled, not guaranteed full-run maxima. Near the largest 128K input tier, mean prefill was 236.065 tok/s and decode 25.394 tok/s across three requests. Minimum directly sampled free VRAM was 1610 MiB. The 128K generator differed from earlier tiers, limiting matched comparisons.

### Partial telemetry

A one-second capture covers 48 minutes 16 seconds of the 128K suite, with 2886 P40 samples, 2840 at ≥90% utilization. Mean power within that high-utilization subset: 162.484 W; sampled maximum 173.31 W and 57°C. Capture ended under load before the suite finished. These are interval-only GPU measurements, not whole-system energy or full-run thermal maxima.

### Historical throughput (descriptive only)

Earlier P40 short-prompt tests reported Qwen3 30B Q4 61.42 tok/s, Qwen3-Coder 30B Q4 61.60 tok/s, GPT-OSS 20B MXFP4 51.04 tok/s. Different runtimes, quantizations, prompts and settings prevent a controlled ranking. Previous largest demonstrated gateway input was 56197 tokens versus 130034 here (2.31×); this is a comparison of tested input lengths, not a model capability ceiling.

## Reproduction and limitations

[Reconstructed throughput script](../../../../../benchmarks/throughput/bench_001.py) follows the documented prompt and settings. [Synthetic tool selection script](../../../../../benchmarks/tool-calling/bench_004b.py) is a public-safe adaptation using fictional hostnames and a synthetic loopback address; it is not the original run script. Neither public script has yet been independently rerun on hardware. Original private raw responses and telemetry are not distributed; summary-only provenance is explicit. Exact historical retrieval generator and complete raw evidence are not available in this release. Do not infer general reasoning ability, production agent safety or energy efficiency from the tests.

## Lessons

JSON-only instructions did not guarantee parseable output. Explicit JSON-object response mode corrected all five tested cases; external schema/value validation remains necessary. Use a loopback-only laboratory endpoint, preserve rollback configurations, and capture telemetry separately from terminal sessions. Avoid competing GPU workloads. Inspect the actual runtime and tensor placement rather than assuming all weights are resident on the accelerator.
