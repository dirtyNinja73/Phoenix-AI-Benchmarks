# BENCH-005J — MTP agent reliability A/B/A results

Observed Dec 5 2026, Strata 0.2.28 Compact 8K, Tesla P40, same existing 005G and 005G-R1 harnesses, 39+13 requests per phase, 156 total. All phases complete; exit 0; original baseline restored healthy. Each phase 41/52 (78.85%), no MTP-only regressions or improvements under the harness comparison (both controls agree for the reported failures). Runtime draft counters present in all 52 responses per phase: off 0/0, on 1741 accepted /2263 proposed = 76.933%, off 0/0. Mean wall seconds A1 5.646, B 5.474, A2 5.637; reduction 2.97% vs mean controls.

| Category | Pass per phase | A1 s | B s | A2 s | B accepted/proposed |
|---|---:|---:|---:|---:|---:|
| Automatic tool | 24/24 | 6.555 | 6.573 | 6.546 | 450/603 |
| Direct answer | 6/6 | 7.650 | 7.557 | 7.639 | 270/414 |
| Forced tool | 3/3 | 6.315 | 6.426 | 6.306 | 33/45 |
| Strict JSON semantic | 0/3 | 2.744 | 2.520 | 2.740 | 81/99 |
| Subnet reasoning enabled | 3/5 | 6.315 | 5.097 | 6.302 | 623/765 |
| Subnet reasoning off | 2/5 | 2.743 | 2.503 | 2.738 | 137/163 |
| Tool result | 0/3 | 2.796 | 2.579 | 2.791 | 78/93 |
| Enforced JSON tool result | 3/3 | 3.165 | 2.989 | 3.160 | 69/81 |

MTP regression qualification passed within this fixed suite; absolute qualification REVIEW_REQUIRED. Strict JSON can be syntactically valid yet semantically wrong; observed incorrect subnet network address. Tool-result parsing fails without format enforcement, succeeds with it on tested fixture. No arbitrary tools executed; synthetic fixtures not live closed-loop agent tests. No output byte-equivalence claim from pass/fail comparisons. Short calls get limited or negative latency benefit; reasoning enabled ~19.2% reduction despite unchanged accuracy. Use deterministic validators/calculators for infrastructure facts; enforce output schemas and validate semantic results. Do not grant production authority based on tool-selection scores. Next context scaling and diverse closed-loop mock agent suite. No GPU energy claim for this run without telemetry audit.
