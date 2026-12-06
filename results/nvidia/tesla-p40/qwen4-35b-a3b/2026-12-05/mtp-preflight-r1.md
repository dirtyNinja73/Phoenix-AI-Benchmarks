# BENCH-005I — Corrected MTP preflight R1

Observed 2026-12-05 20:11:51 EST. Strata 0.2.28 (terminal build 0.1.75 (fourth version component: 0)), Qwen4-35B-A3B Compact, single Tesla P40, 8192 context, PLE Q4, parallel 1, reasoning and vision off. Corrected flags: `--mtp on --drafting mtp`.

- Human-readable plan accepted; JSON plan ok=true, settings.mtp=on, settings.drafting=mtp, engine_usable=true, download.gb=0.
- File discovery found MTP tooling, not an independently identified weight sidecar. The plan is not proof of runtime drafting or compatibility.
- Existing llama.cpp baseline remained healthy; no deployment occurred.
- Next: controlled OFF/ON/OFF comparison with identical workload and settings, preserve raw responses, verify proposed/accepted drafting counters or engine evidence, measure wall throughput, quality, VRAM and GPU power, restore baseline. No speedup claimed.
