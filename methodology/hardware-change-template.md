# Hardware change A/B record — template

## Purpose
- Research question: Was the upgrade worth it?
- Baseline profile / evidence:
- Candidate profile / change date:
- Changed component and acquisition cost (optional):
- Hypothesis (not a result):

## Procedure
1. Capture baseline using the [benchmark run template](benchmark-run-template.md).
2. Record firmware, thermal baseline, configuration, model hashes, runtime digest and actual hardware state.
3. Change one component where possible; document unavoidable differences, including BIOS, cooling or memory settings.
4. Validate POST, hardware enumeration, memory, temperatures and service health before benchmarking. On instability, stop and restore the known-good component/configuration.
5. Repeat the identical benchmark scripts, inputs, settings, cache policy, warm-ups and sample counts. Use at least five short throughput measurements and matched task-specific tests; use the same context tiers and fixtures.
6. Compare accuracy, throughput, prefill, decode, TTFT, latency, VRAM/RAM, sustained power/temperature and reliability. No peak-only energy conclusions.
7. Record findings and repeat if results are noisy or conditions were not matched.

| Metric | Before | After | Absolute change | Relative change | Interpretation |
|---|---:|---:|---:|---:|---|
| Prefill tok/s | | | | | |
| Decode tok/s | | | | | |
| Median wall latency | | | | | |
| Accuracy | | | | | |
| GPU peak sampled W | | | | | |
| Whole-system energy per task (if measured) | | | | | |

Relative change = (after - before) / before × 100%; undefined for zero baseline. Report percentage-point change for accuracy. Lower latency/power is not necessarily a regression; explain metric direction. Give uncertainty/dispersion and avoid causal claims if multiple variables changed.

## Verdict
- Worth the upgrade? Yes / No / Inconclusive, by workload.
- Cost, performance, reliability and operational tradeoffs:
- Evidence links and missing metrics:
- Rollback status:
