# PHX-NEM-001 — Nemotron-Labs Cascade-3 qualification

**Status:** Queued research, not executed. Approved documentation update 2026-12-21. Finish the current [PHX-PERF-003 workload-aware qualification](PHX-PERF-003-workload-qualification.md) before starting this experiment. No leaderboard change, deployment or production promotion.

## Research summary

NVIDIA announced Nemotron-Labs Cascade-3 on December 18, 2026. Its model card describes 31.58B total and approximately 3B active parameters, 52 layers (23 Mamba, 23 MoE, six attention), two KV heads, and a configured 1,048,576-token maximum. It is a text model released under OpenMDW 1.1; review license terms and any GGUF distribution conditions before redistribution. NVIDIA describes training on nearly one million agentic environments and tasks. Vendor benchmark results and community demonstrations are not Phoenix measurements.

### Architecture and estimated attention state

The supplied video estimates 6 KiB/token of F16 attention KV for Cascade-3 versus 25 KiB/token for Qwen4-35B-A3B (including its sparse index). Under those assumptions, the arithmetic is:

| Populated tokens | Cascade-3 estimated GiB | Qwen4 estimated GiB |
|---:|---:|---:|
| 32768 | 0.1875 | 0.78125 |
| 65536 | 0.375 | 1.5625 |
| 131072 | 0.75 | 3.125 |
| 262144 | 1.5 | 6.25 |
| 1048576 | 6 | 25 |

Approximately 76% lower estimated per-token attention storage, not a claim of total runtime VRAM or actual context capacity. Excludes Mamba recurrent state, weights, alignment, workspace, allocation overhead, concurrency and implementation-specific state. Verify actual resident memory and retrieval correctness. Configured context is not demonstrated populated input.

### Published quality and throughput evidence

NVIDIA's model card reports the following scores (percent); these are upstream evaluations, not a matched local GGUF comparison.

| Benchmark | Cascade-3 | Qwen4-35B-A3B |
|---|---:|---:|
| DeepSWE v1.1 | 55.4 | 61.8 |
| Terminal Bench 2.1 | 85.3 | 85.7 |
| Terminal Bench 4.0 | 19.1 | 19.9 |
| Terminal Bench 4.1 | 18.5 | 21.2 |
| NL2Repo | 55.6 | 51.7 |

The supplied video reports heterogeneous community throughput examples (DGX slice 160.5 versus 98.5 tok/s, RTX 5090 334–345 Cascade versus about 170 plain Qwen4, RTX 4060 8 GB 37–41 versus about 48–50 on Qwen4 Lean). Different quantizations, engines, prompts, context and speculation prevent general causal speed claims. The video also describes a small coding suite with unequal token budgets: Qwen4 21/24 at 12K, Cascade 16/24 at 32K, with substantially more reasoning on Cascade (88% vs 47%). These are video-reported observations, not independently verified local results. Treat debugging, log analysis and repository repair as hypotheses; do not assume faster decoding means better coding or shorter completion time.

## Candidate matrix (not staged)

| Candidate | Approximate file size | Decision |
|---|---:|---|
| Patriot IQ4_NL | 18.90 GB (~17.6 GiB) | First candidate; reported Q8 backbone, lower precision routed experts |
| Patriot Q5_0 | 22.7 GB | Optional quality comparison, reported in video; verify file and size |
| Patriot MXFP4_MOE | 17.98 GB | Optional, verify engine/architecture support |

The Patriot IQ4_NL and MXFP4 size reports were corroborated by a third-party configuration listing; direct primary Patriot model-card retrieval was unavailable at review. Exact GGUF revision, checksum, tensor layout, source license and compatibility are still unresolved. The video reports K-quant alignment can inflate nominal Q4_K_M to ~24.5 GB; inspect actual tensors rather than assume nominal quant or size. No download or binary is distributed here.

Community configuration uses llama.cpp b13468 (87a9305f0), confirmed upstream as a release/pre-release dated Dec 18. Existing b13368 remains the Qwen reference. b13468 is a reported working configuration, not a verified minimum. Pin a separate image digest and validate binary, CUDA runtime and GPU compatibility before use. Do not replace qualified images or drivers. Text-only inference; no assumption of vision support or native speculation. Start with F16 state/cache, model-recommended sampling (temperature 1.0, top_p 0.95, verify top-k disabled semantics), thinking on, explicit bounded output and agent turn/deadline limits. Verify chat template and tool parser; compare alternative effort/think settings only if supported and separately scored.

## Execution order and gates

| Phase | Scope | Acceptance criteria |
|---|---|---|
| 001A | Read-only engine/model/license preflight | Provenance, hashes, supported flags, GPU compatibility, current workloads, approved resource gates and restoration plan |
| 001B | Isolated placement | Small context and bounded request first; actual placement, memory, swap, thermal, power and no runtime errors |
| 001C | Matched Qwen/Cascade workloads | Same frozen tasks, scoring, actual input and bounded output where practical; report native template/sampling differences and both raw speed and task accuracy/latency |
| 001D | Context ladder | 8K/32K/64K/128K targets; actual populated input and reserved output budget, marker retrieval, memory and latency; stop at first failed gate |
| 001E | Mock tools and repair | Exact tool selection/args/results, correct final answer, denied unauthorized actions; sandboxed synthetic fixtures only |
| 001F | Thinking and concurrency | Reasoning vs visible tokens, per-task deadlines/turn limits, per-request/aggregate throughput, fairness and correctness; stop on loops/truncation/resource violations |
| 001G | Cross-rig | Repeat eligible matched configurations independently; architecture/thermal clearance required |
| 001H | Isolated agent integration | Existing qualified backend retained, restricted mock tools, independent QA, human approval and rollback; no production switch |

Use existing PHX-PERF-003 CHAT/DOC/JSON/CODE/REASON/CTX/AGENT/PAR fixtures when frozen. For the 8K/32K/64K/128K ladder, record new versioned context fixtures without relabeling the existing 4/16/32/64K IDs. Add synthetic log triage, configuration diagnosis, pre-existing bug repair, and repository analysis fixtures. Score verified root cause, evidence references, exact patch/test outcome and no unauthorized tool calls independently. A high token rate or exact deterministic wrong output is not success; incomplete reasoning-only responses and timeouts remain failures of completed task qualification. Record cold/warm, uncached input, TTFT/first visible content, decode, end-to-end wall, token totals, GPU and host resource intervals, and coverage. Match engine build across model arms where compatible or label confounded comparisons; do not compare native sampling profiles as if identical. No model-generated shell execution outside restricted reviewed sandbox.

First experimental host: RTX 3060 12 GB (hybrid placement, only after current Qwen qualification). RTX 3070 8 GB only after cooling clearance. Tesla P40 24 GB may be a strong memory fit for IQ4_NL, not proof of fully resident inference; verify Pascal CUDA12 support and buffer headroom, and protect existing workloads with approved maintenance. V100 electrical hold unchanged. Freeze resource thresholds before each arm, preserve pinned images and baseline, use disposable loopback servers/read-only weights, stop on memory/thermal/error or correctness failures, restore original state. Production promotion requires separate operator approval plus operational validation. No new leaderboard record until measured.

## References

- [NVIDIA official research announcement](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/) and [official model card](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Patriot community GGUF candidate](https://huggingface.co/PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF)
- [Community configuration report](https://rigperdollar.com/models/nemotron-cascade-3-30b-a3b/)
- [llama.cpp b13468 release](https://github.com/ggml-org/llama.cpp/releases/tag/b13468)
- [Video research and supplied transcript](https://www.youtube.com/watch?v=fC7iERmI8xM)

Information current as of 2026 — verification required. Sources reviewed 2026-12-21. No independently reproduced Cascade results.
