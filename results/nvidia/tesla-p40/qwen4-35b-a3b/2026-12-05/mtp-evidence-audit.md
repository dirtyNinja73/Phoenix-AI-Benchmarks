# BENCH-005I — MTP evidence audit

Observed 2026-12-05 20:35 EST. Offline audit of BENCH-005I controlled A/B/A experiment: Strata Compact Q4 PLE, 8K, Tesla P40, temperature 0, seed 42, 15 requests of 512 tokens per phase. No inference rerun.

| Metric | A1 off | B on | A2 off |
|---|---:|---:|---:|
| Samples | 198 | 179 | 195 |
| Samples >=90% GPU utilization | 187 | 165 | 185 |
| Duration / covered seconds | 197.525 | 178.474 | 194.527 |
| Excluded gaps | 0 | 0 | 0 |
| Mean GPU power W | 132.726 | 143.982 | 133.442 |
| Active mean GPU power W | 138.561 | 153.898 | 138.640 |
| Peak GPU power W | 145.62 | 168.99 | 145.37 |
| Peak GPU temperature C | 52 | 56 | 53 |
| Peak GPU VRAM MiB | 13903 | 14847 | 13903 |
| Integrated GPU energy Wh | 7.298 | 7.154 | 7.226 |

MTP added 944 MiB peak VRAM (+6.79%), active power rose 11.04%, phase duration fell 8.96%, GPU phase energy fell 1.49% relative to mean controls. Energy normalized by 7680 measured completion tokens is 3.404 J/token off vs 3.353 on, including startup, warmup and idle overhead; not isolated inference energy or wall power. Trapezoidal integration of consecutive telemetry samples, intervals >5s excluded (none). No error/warning reported; baseline API healthy.

For each of three fixed workloads, every phase had exactly one unique visible output SHA-256, with 5/5 corresponding content hashes matching for each phase pair. Across workloads, 30/30 MTP vs control pairwise comparisons and 15/15 control vs control comparisons matched. Three unique workload prompts, not 45 independent prompts. Exact content matching establishes observed equivalence, not correctness or universal equivalence. Energy difference small; independent repetitions required to establish robustness. Next: diverse structured output/tool calling and multi-turn agent qualification, then context scaling. Preserve creative slowdown reported in performance results; no production approval yet.
