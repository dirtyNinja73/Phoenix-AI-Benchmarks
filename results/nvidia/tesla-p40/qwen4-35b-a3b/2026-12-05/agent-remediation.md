# BENCH-005G-R1 — Targeted agent remediation

2026-12-05; single Tesla P40, Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. Same llama.cpp Q3 128K and Strata Compact 8K configurations as BENCH-005G. Three original mock tool-result requests replayed with response_format json_object; five distinct IPv4 subnet problems each in reasoning-off and enabled mode, 4096 token allowance in both subnet modes, expected answers computed with Python ipaddress. 13 measured requests per configuration.

| Category | llama.cpp | Strata |
|---|---:|---:|
| Tool-result JSON | 3/3 | 3/3 |
| Subnet reasoning off | 2/5 | 2/5 |
| Subnet reasoning enabled | 5/5 | 3/5 |
| Overall | 10/13 | 8/13 |
| Valid JSON | 13/13 | 13/13 |

Prior tool-result tests scored 0/3 on both due exclusively to Markdown fences; adding response_format fixed all three replays without changing model or runtime. Original scores remain unchanged. R1 is focused on previous failure categories, not a replacement overall benchmark.

Subnet correctness in order of five questions: llama.cpp off P,F,F,P,F; enabled P,P,P,P,P; Strata off F,P,F,P,F; enabled F,P,P,P,F. Strata enabled reasoning counters 186,104,138,156,216 tokens; off counters zero. Enabled mode still produced wrong network/broadcast on first question and 254 instead of 126 usable hosts on fifth. No attribution to engine alone: quantization, context, reasoning implementation and cache differ. Small sample and fixed sequence limit generalization. Actual llama.cpp reasoning token count not explicitly reported in the provided summary; enabled is requested configuration.

Recommendation: enforce JSON response format when appropriate and validate schema and semantic constraints; delegate subnet calculations to deterministic tools, not model guesses. Do not equate syntactically valid JSON with correctness. Keep llama.cpp reference for agent workloads; Strata remains a candidate for constrained hardware. Next long-context qualification. Cleanup exit 0, baseline health restored. No real operational tools called.
