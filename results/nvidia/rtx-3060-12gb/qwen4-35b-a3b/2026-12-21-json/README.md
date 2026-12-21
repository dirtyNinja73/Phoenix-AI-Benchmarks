# PHX-JSON-001 — Structured-output qualification checkpoint

**Date:** 2026-12-21. **Verdict:** bounded initial qualification PASS (001C-R1); extended qualification 001D pending. No production promotion. Operator-observed summary, not independently reproduced.

## Purpose and provenance

Investigate the fenced JSON failure in PHX-PERF-003C without changing the target model or decoding engine. RTX 3060 12 GB, Ryzen 7 7745HX, 64 GB DDR5 (60 GiB OS-visible), Debian 13, NVIDIA 590.48.01, llama.cpp b13368 commit 7b923e60a CUDA 13.5 container, pinned image ID sha256:af9b7016b42932dae96582d4b40e5c14efa0f46634e39e31d4db5bf5be8387cf. Qwen4-35B-A3B-UD-Q3_K_XL two original shards and updated external Q8_0 MTP head verified. External head Unsloth revision 00b08184c5b2e4e98cb4c306ac95f86375950aa4, SHA-256 09ee7bbed8eb6e8108c4d5eadbfb34f24e899a74ebae65a6675e7b0d660d7cf6. Matched 4096 MiB expert cache, CPU MoE, 8192 context, F16 KV, one slot, eight CPU threads, reasoning budget 0, temperature 0, seed 42, max_tokens 512, cache_prompt false.

001A preflight: original evidence and all model hashes verified; exact engine arguments and original requests recovered; idle GPU 11900 MiB free. 001B: independent Python validator self-tests 24/24 (two valid accepted, 22 invalid rejected); frozen artifacts hashed. Original 001C attempt stopped at an erroneous multiline Bash copy command before inference. R1 corrected copying, checked each copied file, and preserved the failure. No model changes.

## Matched experiment

Five isolated sessions in A→B→C→D→E order, one 32-token native warmup per session, three measured requests per arm, separate schema-conflict canaries for C/D/E after measured requests. Same user prompt as PHX-PERF-003C: 12 ordered records, integer ID 1–12, status healthy, enabled boolean true, no Markdown. B added one stronger system instruction; C/D/E applied the same shape-only JSON Schema via chat response_format. A/B/C speculation disabled, D embedded MTP depth 1, E external Q8 head depth 1. No silent cleanup or retries in acceptance. Strict validation requires raw parse, duplicate-key/non-finite constant rejection, exact schema shape and types, exact values/order, normal stop. Canary requires raw parse, shape and normal stop, not the 12 expected semantic values; it conflicts with the schema in its prompt and is evidence of enforcement, not definitive proof of all grammar behavior.

| Arm | Strict passes | Median decode tok/s | Median wall s | Peak sampled VRAM MiB | Min sampled free MiB | Peak sampled temp C | Canary |
|---|---:|---:|---:|---:|---:|---:|---|
| A original | 0/3 | 56.607 | 4.729 | 7097 | 4812 | 41 | N/A |
| B stronger instruction | 3/3 | 62.187 | 3.048 | 7059 | 4850 | 44 | N/A |
| C schema | 3/3 | 59.704 | 2.990 | 7097 | 4812 | 46 | PASS |
| D schema + embedded MTP | 3/3 | 76.652 | 2.493 | 7185 | 4724 | 47 | PASS |
| E schema + external MTP | 3/3 | 80.869 | 2.357 | 8569 | 3340 | 49 | PASS |

15 measured requests: 12/15 strict passes overall, 9/9 schema-constrained; 3/3 separate canaries passed. A failed parsing at character 0 in all three runs; the same failure signature as historical fenced JSON. The R1 console summary does not expose raw A content, so do not assert fences independently reverified. Earlier PHX-PERF-003C had confirmed fences and 9/9 correct diagnostic data, original strict result stays 24/36. A throughput is failed-output throughput; no median valid response exists for A. B–E medians are valid-output medians.

D vs C: +28.39% decode, -16.60% wall; E vs C: +35.45% decode, -21.15% wall. E vs D: +5.50% decode, -5.45% wall with 1384 MiB extra peak VRAM. D preferred as an experimental next baseline to preserve context/cache headroom; E retained as candidate. B shows prompt-only mitigation on this fixture; schema is preferred for machine interfaces with independent validation.

## Verification and limitations

All temporary containers cleaned up; original services unchanged, GPU returned idle (9 MiB used), no reported matching GPU/PCIe kernel faults; host available RAM 57 GiB, swap 160 MiB. Harness, request catalog, copied qualification artifacts, source qualification and original benchmark checksums verified by operator. Sampled resource minima/peaks are not continuous guarantees.

Three repeated requests of one synthetic fixture per arm, fixed order, speed increases within sessions, no interleaving or independent diverse holdout. No loaded-token context sweep, reasoning-enabled tests, complex schema support, real native tool calls, general coding or long-run reliability established. No statistical or production guarantee; no change to historical leaderboard.

## Next: 001D extended qualification

Freeze separate fixtures and independent validators first. Compare fresh and controlled multi-turn histories, then verified reasoning settings at one slot and depth 1, then nested structured data and synthetic mock-tool arguments. Score raw parse, schema, semantic content, completion and authorization separately; deny unapproved action even if schema-valid. Use independent allowlist and mock result association, no real external tools or service changes. Record actual prompt tokens, finish reason, reasoning/visible token counts, end-to-end latency, acceptance and sampled resources. Start D as candidate with C no-spec control; check exact supported reasoning options and API behavior before executing. No larger cache sweep until review; PHX-PERF-003D remains queued. No general correctness, live agent permissions or model promotion claimed.

[Qualification protocol](../../../../../methodology/PHX-JSON-001-structured-output.md) · [Prior matched workload report](../2026-12-21-mtp/README.md).
