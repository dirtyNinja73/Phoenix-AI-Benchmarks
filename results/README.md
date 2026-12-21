# Results

Results will be organized by vendor, GPU, model and run date. [Tesla P40 / Qwen4 — 2026-12-04](nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md): operator-observed summary results; raw evidence not distributed.

- [RTX 3060 / Qwen4 — 2026-12-05](nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md): five-run short-prompt throughput qualification.

- [RTX 3070 hardware qualification — 2026-12-06](nvidia/rtx-3070-8gb/hardware-qualification/2026-12-06/README.md): thermal abort and fan response; no inference result.

- [Tesla P40 / Cloudroom 4-bit — 2026-12-08](nvidia/tesla-p40/qwen4-35b-a3b-cloudroom/2026-12-08/README.md): 64K allocation, 61445 actual input on zero-new-swap retest; summary-only qualification and operational acceptance.

- [GTX 1660 SUPER / Qwen4 — 2026-12-09](nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md): matched x8/x16 and engine comparison, 30 measured runs, summary-only evidence.

- [Tesla P40 / Qwen4 MTP — 2026-12-09](nvidia/tesla-p40/qwen4-35b-a3b/2026-12-09-mtp/README.md): seven configurations, nine sessions, 45 measured coding requests, 270 semantic requests; nonregression passed, overall qualification failed.

- [GTX 1660 SUPER / Qwen4 semantic qualification and repeatability (2026-12-09)](nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-semantic/README.md) — 72/72 revised strict passes, 12 distinct fixtures; separate from fixed-length throughput.

- [GTX 1660 SUPER / Qwen4 PLE qualification (2026-12-09)](nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-ple/README.md): 30 measured runs, mmap experimental baseline, 12/12 strict semantic and token matches.

- [Tesla V100 SXM2 hardware checkpoint (2026-12-16)](nvidia/tesla-v100-sxm2/hardware-qualification/2026-12-16/README.md): mechanical assembly and initial cooling operation, diagrams, host preflight; no V100 inference result.

- [RTX 3060 / Qwen4 Compact Strata context ladder (2026-12-19)](nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/README.md): 65,536 configured context, 58,095 actual input, 56.9 tok/s long decode and 59.8 tok/s short median; bounded retrieval passed, 8K strict JSON failure documented. Separate from historical leaderboard.

- [Tesla P40 / Qwen4 Compact native Strata (2026-12-19)](nvidia/tesla-p40/qwen4-35b-a3b/2026-12-19-strata/README.md): 29,973 input, 42.0 decode tok/s, 6/6 long retrieval; 24K cache 99.87% reuse, original strict format gate failed (2/6). Separate from leaderboard.

- [RTX 3060 / Qwen4 matched MTP workloads (2026-12-21)](nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-mtp/README.md): 36 measured requests, 24/36 strict passes; all nine JSON responses have correct data inside Markdown fences. Original failures preserved, no promotion.

- [RTX 3060 / Qwen4 structured-output qualification (2026-12-21)](nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-json/README.md): 15 measured requests, 12/15 strict, 9/9 schema-constrained; separate canaries 3/3. Bounded initial pass; extended 001D-A/B 18/18 validator tests, 30/30 strict inference, 12/12 mock decisions. No deployment.
