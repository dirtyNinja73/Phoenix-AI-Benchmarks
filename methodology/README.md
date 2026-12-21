# Benchmark methodology

Record an immutable run identifier, date, hardware profile, model source and quantization, runtime version or image digest, configuration and test script version. Record warm/cold cache state and actual token usage.

- **Throughput:** separate prefill and decode, wall time and time to first token; repeat measurements.
- **Context:** report configured capacity separately from actual input tokens; use exact marker scoring and reserve generation space.
- **Structured output:** distinguish semantic correctness, parseability and schema compliance.
- **Tools:** validate actual API tool calls, exact arguments, tool result association, final answers and unwanted calls. Use synthetic fixtures only.
- **Efficiency:** distinguish instantaneous samples, complete capture intervals and whole-system energy. Missing intervals limit conclusions.
- **Comparisons:** use matched settings for causal A/B claims; label unmatched historical comparisons.
- **Provenance:** distinguish maintainer-observed, community-submitted and independently reproduced results.

Publish sanitized raw evidence when available, or explicitly identify summary-only evidence. Never manufacture missing measurements. Preserve failed tests and changes to evaluation rules.

## Reusable records

- [Benchmark run template](benchmark-run-template.md)
- [Hardware change A/B template](hardware-change-template.md)

## Planned agent-assisted benchmark workflow

The next orchestration experiment will assess whether a local agent can
reconcile existing benchmark evidence, plan a bounded run and produce a
reviewable report. Native Hermes Kanban is an evaluation candidate, not a
qualified deployment. See [upstream documentation](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/kanban.md)
and [worker review guidance](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/features/kanban-worker-lanes.md).

| Stage | Evidence and acceptance gate |
| --- | --- |
| Read-only reconciliation | All quantitative claims traceable to existing evidence; missing data explicit |
| Plan and approve | Fixed workload, model, runtime, eligible hardware and human authorization |
| Execute | Approved workload only, bounded resource use, complete run metadata |
| Independent QA | Seeded bad output rejected; corrected result verified against fixtures |
| Delivery | Sanitized artifacts, failures, human verdict and reproducibility limits |

Test permission denial, dependency gating, timeouts, retries, duplicate avoidance
and audit continuity in an isolated environment before any live benchmark.
No autonomous publication, hardware changes or model promotion. Preserve
existing hardware qualification holds. No new measured results or leaderboard
changes; operational infrastructure and private evidence remain unpublished.

### Optional cross-harness comparison

Paperclip is an additional research candidate with documented Hermes adapters,
approval controls and task watchdogs. Evaluate it only after the native Kanban
baseline, using identical evidence fixtures, model/runtime and success criteria.
Measure correct completion, latency, token usage, resource consumption, denied
actions, retries, review and operator intervention. A successful process exit
without valid evidence is a failure. Use one scheduler per task; monetary
budgets do not substitute for local GPU and runtime limits. No deployment or
benchmark result is claimed. See [Paperclip upstream](https://github.com/paperclipai/paperclip).

### Optional voice and screen-agent evaluation

A future isolated comparison may evaluate Freefall against native voice
interfaces using synthetic desktop fixtures. Separate speech recognition,
vision grounding, action correctness, latency, resource use, approval and
interruption behavior. Verify local-only inference for both planning and
decision models, no unexpected network egress, zero injected events in
guidance/dry-run modes and no sensitive capture. Text-only models cannot
directly process screenshots. No operational deployment, new hardware result
or leaderboard change. See [Freefall upstream](https://github.com/walidboulanouar/freefall).

## Workload-aware inference qualification

[PHX-PERF-003](PHX-PERF-003-workload-qualification.md) adds frozen correctness fixtures, speculative acceptance, actual populated context, reasoning vs visible output, per-request and aggregate concurrency, and time to correct completion. Initial isolated workload benchmark reported; strict gate not met.

## Cascade-3 specialist comparison (queued)

[PHX-NEM-001](PHX-NEM-001-cascade-3-qualification.md) reuses frozen PHX-PERF-003 workloads with additional synthetic troubleshooting and repair fixtures. Verify actual populated context, total memory, reasoning and correct completion. No deployment or benchmark result.

## Acceptance-first agent qualification (queued)

[PHX-QA-001](PHX-QA-001-acceptance-first-qualification.md) adds reviewed acceptance contracts before implementation, protected verifier and hidden fixtures, bounded remediation, mandatory correctness and authorization gates, and time-to-correct-completion. Compare matched review workflows with the same independent evaluator. No benchmark or deployment claimed.

## Structured-output qualification

[PHX-JSON-001](PHX-JSON-001-structured-output.md) compares prompt-only controls and schema constraints with and without MTP; strict parsing, exact data, completion and resources are independent gates. Initial and extended bounded screens passed (001D-A/B 30/30 strict inference); reasoning qualification pending.

[Initial results](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-json/README.md) preserve failed controls and separate schema compliance from authorized action.
