# PHX-PERF-003 — Workload-aware inference qualification

**Status:** Initial isolated execution reported; overall strict gate not met. PHX-JSON-001 initial and extended screens passed; 001D-C reasoning next. Research reviewed 2026-12-21. Information current as of 2026 — verification required.

## Purpose

Optimize time to a correct, usable result rather than headline peak tokens/sec. Preserve historical results and qualify changes individually on the RTX 3060 first, RTX 3070 second (only after cooling clearance), then Tesla P40 during an approved maintenance window. No production promotion, V100 electrical-hold release, or new leaderboard result.

## Research and candidate selection

| Candidate | Decision and rationale |
|---|---|
| Updated Unsloth MTP | High priority; compare disabled, existing embedded, updated embedded (separate model revision arm), updated standalone Q8 head (same target whenever compatible). The upstream B200 test reports 146.6 tok/s without MTP, 192.1 previous embedded, 220.8 updated embedded, and 237.9 updated external Q8; not predictions for our fleet. |
| MTP depth | Begin depth 1 and one slot; depth 2 only after verifying pinned build and isolated crash recovery. Issue #33673 includes a single-active-slot crash report, not just multiple slots. |
| KV precision | Compare F16, Q8_0 and Q4_0 at equal actual context and cache state. Q8 may improve sparse decode on compatible CUDA builds; verify PR #33682 inclusion. More VRAM than Q4; benefit not guaranteed. |
| Expert cache | Sweep headroom-aware capacity; separate static offload from dynamic placement and expert cache size. Record realized placement, occupancy/hit metrics where supported and host memory. |
| N-gram vs MTP | Compare speculation disabled, MTP and n-gram separately for copy-heavy edits, code, JSON and prose. Verify flags in pinned binary; no unsupported option assumptions. |
| Reasoning effort | Compare default and low effort on identical tasks; report reasoning tokens, visible output, correctness and wall time. Do not substitute reduced thinking for correctness. |
| Parallelism | Test 1, 2, 4 simultaneous requests only with adequate memory and known-safe speculation depth (start with speculation disabled); report aggregate and per-request throughput, queueing and latency. |
| Strata | Compare qualified native Compact with newer candidate only after provenance and compatibility. v0.2.34 notes emphasize AMD/Intel changes; no inferred NVIDIA gain. Native model tiers and GGUF quantizations are distinct arms. |
| LuceQwen4-35B-Fast | P40 IQ4_NL candidate, not a replacement for a qualified backend. Vendor reports 116/130 vs 117/130 correct and 2.62x completion speed on R9700; 19.28 GiB trunk plus 10.73 GiB host PLE table. Verify CUDA/Pascal support and actual buffer headroom. |
| Basalt / DFlash2 | Hold Basalt: documented primary Blackwell requirement; limited peer support does not qualify standalone Ampere, Pascal or Volta. DFlash2 official drafter targets SGLang NVFP4; investigate native compatible implementation separately. |

## Execution phases and gates

| Phase | Scope | Acceptance |
|---|---|---|
| 003A | Read-only preflight | Hardware, load/thermal status; pinned image identities and build commits; local model hashes and upstream revisions; exact supported flags; check patch ancestry and known defects; disk/VRAM/RAM/swap; preserve rollback and original service states; no downloads or live service changes |
| 003B | Speculation | Matched disabled/embedded/external arms; depth 1 initially; verify acceptance, completion, correctness, no CUDA faults |
| 003C | KV precision/context | F16/Q8/Q4; 4K, 16K, 32K, 64K populated context ladder with reserved output budget; exact retrieval and schema tests; monitor actual VRAM and swap |
| 003D | Workload optimization | Frozen coding tests, JSON schema, prose rubric and reasoning fixtures; n-gram and effort independently compared |
| 003E | Concurrent inference | Single-stream control then 2 and 4 arrivals; aggregate plus per-request rates, queue time, latency, correctness, bounded resource use |
| 003F | Cross-rig qualification | Reproduce eligible configurations independently; hardware/driver compatibility and thermal clearance before use; no cross-architecture assumption |

## Frozen workload catalog (fixtures to be authored and reviewed before execution)

| ID | Workload | Primary gate |
|---|---|---|
| CHAT-001 | Conversation | Completed answer and frozen rubric |
| DOC-001 | Technical documentation | Required facts and format |
| JSON-001 | Structured response | Parse, schema and correct values |
| CODE-001 | Python generation | Deterministic expected unit tests in a restricted sandbox |
| CODE-002 | Synthetic code edit | Patch applicability, tests and unchanged protected regions |
| REASON-001 | Troubleshooting | Correct diagnosis and safe evidence-first sequence |
| CTX-001/002/003/004 | 4/16/32/64K context target | Actual token counts, ordered marker retrieval, output headroom |
| AGENT-001 | Mock tool selection and results | Exact arguments, association, no unauthorized calls, final answer |
| PAR-001/002 | 2/4 concurrent | Each correct and completed; report latency and aggregate speed |

Never execute arbitrary generated commands against live infrastructure. Use reviewed sandboxed fixtures, fixed request parameters/seed, identical prompt tokens when possible, fixed output budget, versioned scoring, and immutable input/output hashes. Distinguish deterministic exact matching from correctness. Record one warmup and at least five measured trials per eligible arm; use interleaved A/B/A controls where practical, median/mean and dispersion. Report p95 only with sample count and note small-sample limits. Cold starts and warm requests are distinct; record actual cached and uncached tokens; retain truncation and reasoning-only runs but never count them as completed answers. Record TTFT/first visible content, prefill/decode, total wall and queue time, acceptance rate where exposed, RAM/VRAM, swap, temperature, sampled GPU power and interval coverage. GPU energy is not whole-system energy. Publish no unmeasured results.

## Stop / rollback / publication

Before any test, freeze a reviewed per-rig free-VRAM, RAM/swap, temperature and power gate based on observed baseline, preserving sufficient inference buffer margin. Stop for resource gate violations, CUDA/OOM faults, failed correctness, unexpected service drift or unauthorized actions; preserve original failure evidence. Use pinned images, read-only model mounts, unique disposable container names, loopback ports, one workload owner and cleanup traps. Restore original service state and recheck baseline. No production endpoint switch, unattended upgrades, or model promotion without separate approval and operational validation. Publish only sanitized summaries and synthetic fixtures; no private logs or identifiers.

## Sources

- [Video and chapter description, Dec 20](https://www.youtube.com/watch?v=3J3ExNrq1cg)
- [Unsloth MTP heads and benchmark](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/MTP)
- [llama.cpp #33673](https://github.com/ggml-org/llama.cpp/issues/33673) and [#33682](https://github.com/ggml-org/llama.cpp/pull/33682); [long-context counterexample #33945](https://github.com/ggml-org/llama.cpp/issues/33945)
- [Strata releases](https://github.com/Niko1221/Strata/releases)
- [Basalt platform requirements](https://github.com/jesdga95/basalt/blob/main/docs/platforms.md)
- [RadixArk DFlash2 model card](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Lucebox Fast report](https://www.lucebox.com/blog/luceqwen4-fast) and [GGUF model](https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF)

Prior published references: [RTX 3060 native Strata 64K](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/README.md), [P40 MTP](../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-09-mtp/README.md). The 3060 Strata result was 56.9 decode tok/s at 58,095 actual input tokens, 59.8 median short-prompt decode at 64K allocation; these are distinct conditions. P40 MTP prior coding exact-equivalence and absolute correctness gates failed. Neither historical result predicts new arm performance.

## Queued model comparison

[PHX-NEM-001](PHX-NEM-001-cascade-3-qualification.md) is a separate model qualification after this program. Reuse frozen workloads, protect the Qwen reference and report distinct quantization/runtime arms. No new performance claims.

## December 21 — executed phase reconciliation

The original table above is the planning map, not the actual execution sequence. 003A preflight and candidate staging, 003B smoke, and 003C matched MTP workloads were executed in isolation. [003C report](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-mtp/README.md): 24/36 strict passes, 0/9 raw JSON, 9/9 diagnostic exact values after removing Markdown fences; original verdict retained. [PHX-JSON-001](PHX-JSON-001-structured-output.md) was next, then 003D expert-cache CPU miss share sweep following review. KV/context, real workload, concurrency and cross-rig experiments remain queued; freeze exact phase mapping before execution. No production promotion or leaderboard change.

## PHX-JSON-001 initial screen complete

[001C-R1 results](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-json/README.md): bounded PASS, 9/9 schema-constrained, 3/3 canaries, 12/15 overall. 001D extended JSON/agent mock tests next; then review before 003D CPU miss-share sweep. Earlier phase status is historical. No promotion or leaderboard change.

## December 21 — Extended checkpoint

001D-A extended independent validator 18/18 self-tests; 001D-B 30/30 strict measured requests (C and D 15/15 each), including fresh, synthetic history (1039 actual input tokens), nested JSON and 12/12 mock policy decisions. D embedded MTP depth 1 gained 17.84–29.71% median decode across five matched fixtures with 90 MiB more sampled peak VRAM (7187 MiB; 4722 MiB minimum free). Six isolated sessions, three repeats per fixture/arm, reasoning budget 0. No actual tools executed; mock agreement does not establish authorization enforcement. Prior failures preserved. Next 001D-C reasoning compatibility after pinned help/API check, then separate native mock tool-call qualification and review before 003D. Not a production promotion.


## 2026-12-21: PHX-PERF-003D-B/C expert-cache qualification

RTX 3060 12 GB, Qwen4-35B-A3B UD Q3_K_XL, pinned llama.cpp b13368 CUDA 13 engine, embedded MTP depth 1, CPU MoE, CPU cache sharing 0, 8192 configured context, F16 KV, zero reasoning budget. Only expert-cache capacity varied. B: ascending ladder, one request per fixture per arm, 20/20 strict. C: balanced four rounds, 16 isolated sessions and 80/80 strict, four repeats per fixture per arm. Operator-reported evidence manifest verification and exit 0; no actual tools or production promotion.

| Cache MiB | B mean decode t/s | C mean fixture median decode t/s | C mean fixture median prefill t/s | C sum fixture median wall s | Peak VRAM MiB | Min free MiB |
|---:|---:|---:|---:|---:|---:|---:|
|4096|64.55|64.747|167.795|14.933|7187|4722|
|5120|70.52|70.508|183.238|13.697|8209|3700|
|6144|75.19|75.232|198.407|12.764|9233|2676|
|7168|78.69|78.638|214.332|12.055|10257|1652|

C execution order E0/E1/E3/E2; E1/E2/E0/E3; E2/E3/E1/E0; E3/E0/E2/E1. All candidates 20/20 strict, zero reasoning output, 1084/1100 draft tokens accepted (98.55%) each, peak temperature <=53 C. E3 vs E0 +21.45% decode, +27.73% prefill, 19.27% lower combined median wall; E2 +16.19% decode and retains 1024 MiB more free memory than E3. E3 history median 85.879 t/s (not aggregate). Per-fixture decode CV at most 1.11%. B/C aggregate difference <0.31%. Mock policy agreement 32/32 in C is not live authorization. Actual prompts <=1039 tokens; no cache-hit telemetry, long-context or expanded-cache reasoning qualification. Sampled memory is not instantaneous peak guarantee. No automatic winner selection. Candidate profiles: CONTEXT 4096, BALANCED 6144, PERFORMANCE 7168 MiB. Avoid 8192 MiB cache under current 1024 MiB reserve. Next: 003D-D expanded correctness/reasoning, 003D-E CPU cache-miss sharing, 003D-F reconciliation; native tool-call qualification remains pending.
