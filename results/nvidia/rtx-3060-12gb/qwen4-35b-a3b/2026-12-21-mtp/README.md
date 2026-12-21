# PHX-PERF-003C — Matched MTP workloads and JSON root cause

**Date:** 2026-12-21. **Verdict: REVIEW REQUIRED — 24/36 strict passes; no promotion.**

Operator-observed summary evidence on RTX 3060 12 GB, Ryzen 7 7745HX, 64 GB DDR5 (60 GiB OS-visible), Debian 13, NVIDIA driver 590.48.01. llama.cpp v1.2.0-dev b13368, commit 7b923e60a, CUDA 13.5 container; target Qwen4-35B-A3B-UD-Q3_K_XL two GGUF shards, verified against the preserved manifest. 4096 MiB expert cache, CPU MoE, 8192 context, F16 KV, one slot, eight CPU threads, reasoning budget 0, seed 42 and temperature 0 for chat fixtures. B0: speculation disabled; B1: embedded MTP depth 1; B2: external Q8_0 MTP depth 1 (Unsloth revision 00b08184c5b2e4e98cb4c306ac95f86375950aa4, SHA-256 09ee7bbed8eb6e8108c4d5eadbfb34f24e899a74ebae65a6675e7b0d660d7cf6). No target weights replaced.

## Design and results

Nine isolated server sessions, three rotated rounds (B0/B1/B2, B1/B2/B0, B2/B0/B1), four measured requests per session plus warmups. Three repetitions per arm/workload; not 36 distinct tasks. Short fixtures only. Native fixed 192 tokens checks generation, not semantic correctness. Code checks a narrow fixed AST, not arbitrary program correctness.

| Workload | B0 median decode / wall / passes | B1 median decode / wall / passes | B2 median decode / wall / passes |
|---|---|---|---|
| Native | 64.205 tok/s / 3.131 s / 3/3 | 68.910 / 2.939 / 3/3 | 70.152 / 2.884 / 3/3 |
| JSON | 51.858 / 5.138 / 0/3 | 67.194 / 4.119 / 0/3 | 68.995 / 4.015 / 0/3 |
| Code | 49.173 / 1.698 / 3/3 | 62.024 / 1.427 / 3/3 | 63.467 / 1.387 / 3/3 |
| Prose | 52.883 / 3.788 / 0/3 | 61.784 / 3.178 / 3/3 | 60.989 / 3.195 / 3/3 |
| Total | 6/12 | 9/12 | 9/12 |
| Peak sampled VRAM MiB | 7069 | 7149 | 8537 |
| Minimum sampled free VRAM MiB | 4840 | 4760 | 3372 |

B1 native +7.33%, code +26.13% versus B0; B2 native +9.26%, code +29.07%. JSON decode gains (+29.57% and +33.05%) are **failed-format throughput**, not successful structured output. B2 adds 1388 MiB sampled peak VRAM over B1 for ~1.8% higher native decode. Prose outputs differ in length, so wall and correctness matter. B1 is the preferred experimental candidate for further testing, not production. Maximum sampled GPU temperature 51°C. Original services unchanged; no matching GPU/PCIe errors reported; GPU returned idle.

## Read-only RCA

All nine JSON responses stopped normally, with 241 completion tokens, 629 visible characters and zero reasoning characters. Identical visible content across configurations and repetitions (SHA-256 8e7a2463dbfcfc7b400402e6b662ed2ffdeefc9c8e8b79d5d0f571f07708fdad). Each response contained the exact 12 expected objects inside Markdown JSON fences. Raw JSON parsing failed at character 0 in all nine; removing the enclosing fences for diagnosis only recovered exact expected data 9/9. No truncation or incorrect values in this fixture. MTP is not the differentiating factor in this observed failure; broader interactions remain untested.

The prose gate required 90–130 words and RAM, PCIe, expert cache and VRAM. B0 returned 138 words every time; B1/B2 returned 125 words and satisfied the rubric. Original strict score remains 24/36. A hypothetical fence-tolerant diagnostic score of 33/36 is not a qualification result. Original evidence files checksum verified by operator; no containers launched or models loaded for RCA.

## Next gate

PHX-JSON-001 compares prompt-only, stronger instruction and schema-constrained generation without and with MTP. Keep original responses and scoring immutable. Do not silently strip fences, alter schema after seeing results, or treat parse success as correct data. Resume cache tuning after structured-output review. No deployment or leaderboard change. No independent reproduction; raw private logs are not published.

[Next structured-output experiment](../../../../../methodology/PHX-JSON-001-structured-output.md).
