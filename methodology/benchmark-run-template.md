# Benchmark run record — template

Copy this file for each independent test. Keep baseline results immutable; create a new record for reruns.

## Identification
- Run ID / date (time zone):
- Hardware profile ID / immutable revision link:
- Benchmark ID / script commit:
- Operator-observed, community-submitted or independently reproduced:
- Raw evidence availability / sanitization status:

## Hardware and runtime
- Motherboard vendor/model/revision; BIOS:
- CPU SKU / cores / threads / power limits:
- RAM vendor/model/type; per-module capacity/count; rated and configured MT/s; total:
- GPU vendor/model/VRAM; power cap; PCIe negotiated link:
- Cooling, case, PSU; ambient temperature if measured:
- OS/kernel, GPU driver, toolkit/runtime version or image digest:
- Model source, model file hashes, quantization:
- Context, actual input, output limit, layers/tensor offload, batch/microbatch, parallelism:
- Sampling, seed, template, JSON constraints, cache policy/state:
- Background workload and startup/health status:

## Test design
- Hypothesis / primary metric:
- Fixed variables; changed variable:
- Workload/fixtures and expected outputs:
- Warm-up count, repetitions, order, pause, timeout:
- Pass/fail and stop criteria:
- Evidence capture interval, collection start/end, coverage:

## Results
| Run | Prompt tokens | Generated tokens | Cached tokens | Prefill tok/s | Decode tok/s | TTFT s | Wall s | Correct/total | Error |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| | | | | | | | | | |

| Resource | Idle | Loaded mean | Sampled peak | Coverage / units |
|---|---:|---:|---:|---|
| GPU VRAM | | | | MiB |
| System RAM | | | | GiB |
| GPU temperature | | | | °C |
| GPU power | | | | W |
| Whole-system power (if measured) | | | | W |

Report mean, median, dispersion, sample count, errors and accuracy separately. Record missing measurements as not collected; do not substitute zeros. Distinguish partial telemetry from complete capture.

## Assessment
- Pass/fail:
- Findings and limitations:
- Deviations / failures / remediation:
- Reproduction instructions:
- Publication review: no real addresses, private hostnames, credentials, serials, unreviewed raw logs or personal data.
