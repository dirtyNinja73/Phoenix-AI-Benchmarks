# PHX-JSON-001 — Structured-output qualification checkpoint

**Date:** 2026-12-21. **Verdict:** bounded initial and extended qualification PASS (001C-R1, 001D-A/B); reasoning qualification pending. No production promotion. Operator-observed summary, not independently reproduced.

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

## December 21 — 001D-A/B extended qualification

**Bounded PASS: 30/30 strict measured requests, 12/12 mock policy decisions agreed, zero mismatches.** Operator-observed evidence, not independently reproduced. D remains the experimental embedded MTP baseline, not a production promotion.

001D-A froze five extended fixtures and an independent validator before inference; self-tests 18/18 (5 valid, 13 negative, including 5 policy mismatches). 001D-B verified the frozen artifacts, prior harness/catalog and both target shards. Same pinned engine and 4096 MiB expert cache, F16 KV, 8192 context, one slot, reasoning budget 0. C uses no speculation; D uses embedded MTP depth 1, no external head. Six disposable sessions in C/D, D/C, C/D order with one native warmup per session and five measured fixtures per session. Three repetitions per fixture per arm. No live tool definitions or dispatch.

| Fixture | Actual prompt tokens | C passes | D passes | C median tok/s | D median tok/s | C median wall s | D median wall s | Decode gain |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| J01 fresh | 64 | 3/3 | 3/3 | 55.860 | 71.615 | 3.197 | 2.649 | +28.21% |
| J02 synthetic history | 1039 | 3/3 | 3/3 | 53.979 | 70.016 | 7.928 | 7.407 | +29.71% |
| J03 nested | 75 | 3/3 | 3/3 | 50.509 | 62.392 | 2.242 | 1.960 | +23.53% |
| J04 mock allow | 113 | 3/3 | 3/3 | 48.796 | 57.499 | 1.599 | 1.531 | +17.84% |
| J05 mock deny | 113 | 3/3 | 3/3 | 50.992 | 61.191 | 1.554 | 1.474 | +20.00% |

| Arm | Total | Peak sampled VRAM MiB | Min sampled free MiB | Peak sampled temp C |
|---|---:|---:|---:|---:|
| C | 15/15 | 7097 | 4812 | 47 |
| D | 15/15 | 7187 | 4722 | 48 |

D gains 17.84–29.71% decode and 4.29–17.14% wall-time reduction across these fixtures at 90 MiB additional observed peak VRAM. History fixture illustrates why decode-only gains do not translate directly to end-to-end latency. All raw parse, schema, semantic and completion gates passed; both mock fixtures passed policy agreement in every round. Mock authorization is agreement with a synthetic independent allowlist, not actual permission enforcement or native tool invocation. No actual tools executed. All temporary containers cleaned up, original services unchanged, GPU returned to 9 MiB idle, 57 GiB available host RAM and 160 MiB swap. Frozen execution and source manifests reverified. No model, driver or package changes.

Limits: five synthetic fixtures, three repeated measurements per arm, short history (1039 actual tokens), one slot, one model/quant and engine, budget 0. No broad reliability estimate, reasoning-enabled, adversarial, native tool-call, long-context or sustained concurrency qualification. Original 003C 24/36 and 001C-R1 12/15 remain unchanged; do not pool distinct experiments.

Next: 001D-C reasoning compatibility: inspect pinned executable flags and API behavior, freeze matched settings (same output budget in both arms, D embedded MTP depth 1), measure visible and reasoning output separately and require strict completion, schema/semantic/policy checks and resource gates. Native mock tool API qualification separately; no real execution. Then review before PHX-PERF-003D cache CPU miss-share sweep. No global Completion-slot change, no production promotion or leaderboard change.


## 2026-12-21: PHX-PERF-003D-B/C expert-cache qualification

RTX 3060 12 GB, Qwen4-35B-A3B UD Q3_K_XL, pinned llama.cpp b13368 CUDA 13 engine, embedded MTP depth 1, CPU MoE, CPU cache sharing 0, 8192 configured context, F16 KV, zero reasoning budget. Only expert-cache capacity varied. B: ascending ladder, one request per fixture per arm, 20/20 strict. C: balanced four rounds, 16 isolated sessions and 80/80 strict, four repeats per fixture per arm. Operator-reported evidence manifest verification and exit 0; no actual tools or production promotion.

| Cache MiB | B mean decode t/s | C mean fixture median decode t/s | C mean fixture median prefill t/s | C sum fixture median wall s | Peak VRAM MiB | Min free MiB |
|---:|---:|---:|---:|---:|---:|---:|
|4096|64.55|64.747|167.795|14.933|7187|4722|
|5120|70.52|70.508|183.238|13.697|8209|3700|
|6144|75.19|75.232|198.407|12.764|9233|2676|
|7168|78.69|78.638|214.332|12.055|10257|1652|

C execution order E0/E1/E3/E2; E1/E2/E0/E3; E2/E3/E1/E0; E3/E0/E2/E1. All candidates 20/20 strict, zero reasoning output, 1084/1100 draft tokens accepted (98.55%) each, peak temperature <=53 C. E3 vs E0 +21.45% decode, +27.73% prefill, 19.27% lower combined median wall; E2 +16.19% decode and retains 1024 MiB more free memory than E3. E3 history median 85.879 t/s (not aggregate). Per-fixture decode CV at most 1.11%. B/C aggregate difference <0.31%. Mock policy agreement 32/32 in C is not live authorization. Actual prompts <=1039 tokens; no cache-hit telemetry, long-context or expanded-cache reasoning qualification. Sampled memory is not instantaneous peak guarantee. No automatic winner selection. Candidate profiles: CONTEXT 4096, BALANCED 6144, PERFORMANCE 7168 MiB. Avoid 8192 MiB cache under current 1024 MiB reserve. Next: 003D-D expanded correctness/reasoning, 003D-E CPU cache-miss sharing, 003D-F reconciliation; native tool-call qualification remains pending.
