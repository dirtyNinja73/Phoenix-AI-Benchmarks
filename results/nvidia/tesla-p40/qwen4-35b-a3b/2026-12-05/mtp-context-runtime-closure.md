# BENCH-005K-A closure
Both sequential runtime matrices completed, final second 128K pair exit 0, matrix completion marker observed, no remaining benchmark/Strata engine processes, original llama.cpp 128K container healthy and API status ok. 48 measured short-prompt requests across 16 phases, 2 matrices; all requested runtime contexts confirmed and drafting verified. 128K mean wall throughput 41.7995 off vs 54.2165 on (+29.71%); 903/1149 accepted per enabled phase. This is configured-context short-prompt qualification, not full-length input performance. Next BENCH-005K-B progressive long-input retrieval and decode, separate prefill and decode, verify prompt counts and avoid duplicate matrix launches.

## Replicated results

Mean wall-clock generation tokens/s across two sequential matrices (six measured requests per mode per configured context):

| Context | MTP off | MTP on | Gain |
|---|---:|---:|---:|
| 16K | 41.869 | 53.718 | 28.3% |
| 32K | 41.857 | 52.789 | 26.1% |
| 64K | 41.777 | 53.280 | 27.5% |
| 128K | 41.800 | 54.217 | 29.7% |

Each enabled phase accepted 903 of 1149 draft tokens (78.59%). Repeated short-prompt results demonstrate repeatability, not generalization to every workload or full-context input.

## Hardware change gate

Recommendation: retain the current hardware and software revision until BENCH-005K-B captures the long-input Strata baseline, including actual prompt tokens, retrieval correctness, prefill and decode throughput, host memory, VRAM, telemetry, and rollback validation. Preserve full component inventory, BIOS settings, model hashes, engine versions and launch flags. Then change one variable at a time and rerun the same workloads and sampling settings. Report observed gains, regressions, energy scope and limitations; do not assume the upgrade is beneficial. No upgrade has been performed or qualified by this benchmark.
