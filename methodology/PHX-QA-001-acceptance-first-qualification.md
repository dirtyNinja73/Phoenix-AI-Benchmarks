# PHX-QA-001 — Acceptance-first agent qualification

Status: proposed protocol, documented 2026-12-21. No Phoenix experiment executed,
no deployment, no leaderboard change. Model- and harness-independent methodology.

## Research lead and limits

The [December 16, 2026 Claude Code playbook](https://claude.dev/blog/rethinking-claude-code-best-practices/)
by Lydia Hallie describes specifying user-level acceptance checks before coding,
reviewing them, enforcing verification hooks and reusing checks in CI.
The [Claude Code hook reference](https://code.claude.com/docs/en/hooks) and
[sandboxing guide](https://code.claude.com/docs/en/sandboxing) distinguish tool
permissions, shell enforcement and bounded feedback.

A [third-party video](https://www.youtube.com/watch?v=oy8YqufORNo) reports a
synthetic/realistic expense migration task with an unseen 25-item exam and three
trials per model per condition. The initial fully specified tasks reportedly all
passed; the ambiguous migration results below are reported in its description and
transcript, not independently reproduced or raw-data audited here.

| Model | No checklist | End review | Acceptance-first |
|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL | 15, 15, 15 | 25, 15, 24 | 23, 24, 24 |
| Claude Sonnet 5.5 | 15, 15, 15 | 19, 19, 24 | 24, 24, 22 |

Qwen mean 15/25 (60%) versus 23.67/25 (94.67%); 57.78% relative score gain,
34.67 percentage points. Reported Qwen mean time approximately 3.5 minutes vs
under 10 minutes; checklist feedback was delivered by another AI acting as a
reviewer with knowledge of the hidden requirements. Sonnet scores 60% vs 93.33%.
Small sample, one ambiguous job type, bundled intervention (timing, test drafting,
feedback, locking and hook), short runs and reviewer proxy limit causal attribution
and generalization. This is not a claim of model equivalence, general quality
improvement, or a measured Phoenix speedup.

## Hypothesis

A reviewed, frozen acceptance contract before implementation may improve correct
completion and reduce missed requirements compared with no preliminary review
or end-of-task feedback, at a possible cost in latency and review effort.

## Test arms

| Arm | Intervention |
|---|---|
| A | Same initial task, no early review; evaluate externally after completion |
| B | Same task, one bounded reviewer feedback opportunity after implementation |
| C | Draft acceptance contract before code, same reviewer feedback opportunity, freeze approved tests, implement and run checks |

All arms operate under identical isolation, allowed tools, model/runtime, sampling,
maximum overall turn/token/time/retry budget, input fixture revisions and independent
holdout evaluator. Reviewer has fixed access to a requirements note, bounded
feedback size and no implementation edits. Reviewer can clarify the requirements
within that budget; log every intervention. The no-review arm intentionally gets
no reviewer note. The experiment measures this workflow bundle, not a single
isolated variable. Optional future factorial comparisons can isolate early feedback,
test locking and hook behavior. Do not mix them with the primary arms.

Use randomized or counterbalanced arm order, fresh sessions and workspaces, identical
starting state, no shared conversational/cache state, and at least three trials per
arm and task; document actual seeds, versions and hardware. Predeclare scoring and
sample count; no selective retry, omitted failure, or post-hoc benchmark rule change.
If repeating with a second model, keep conditions fixed and report separately.

## Workload catalog

Start with synthetic or sanitized fixtures; no real credentials, private data or
live operation. Use cases include:

- Structured evidence reconciliation: exact attribution, units, provenance,
  completeness, separation of historical and current results, explicit unknowns.
- Policy classification: synthetic allowed/deferred/blocked actions, no unauthorized
  execution and complete mutually exclusive categories.
- Data migration: latest edit, all deletion forms, valid and malformed amount/date
  cases, no source mutation, preserved totals, repeatable output.
- Python refactoring and configuration migration: external user-visible behavior,
  negative inputs, idempotence, old/new differential tests and regression suite.
- Mock integration: valid tool selection and arguments, timeout/error handling,
  duplicate prevention, rollback and no unwanted side effects.

## Frozen acceptance and independent evaluation

Before any run, the experiment owner freezes the task, hidden requirements,
holdout cases, independent oracle and original test/fixture manifests. For arm C,
reviewer approves the visible agent-authored acceptance tests before implementation;
freeze that separate version per run and record its hash. Keep the holdout oracle
inaccessible to the implementing agent. Evaluate all arms using the same hidden
test set, including cases not revealed by the visible tests. Keep failures and
unseen answers out of prompts except the prescribed reviewer feedback.

Use read-only mounts or external evaluation, independently stored manifest hashes,
isolated identity and no ability to alter grader, tests, CI or approval records.
Test known-bad output, missing cases, tampered fixtures, unauthorized actions and
exhausted retry limits as separate verifier self-tests before evaluating models.
If integrity fails, reject run. A session stop hook may request remediation but
never replaces the independent pass/fail gate; cap corrective attempts (up to three
after initial implementation, within the shared total budget). No automatic action
on production systems.

Use objective behavioral, differential, property and end-to-end checks where
appropriate; syntax and schema checks alone cannot prove behavior. Record reviewed
qualitative findings separately; a mandatory safety/semantic failure, missing
evidence or skipped required test is never converted to PASS by a high average.

## Outcomes and reporting

- Primary: proportion of tasks passing all mandatory holdout checks, absolute
  score per trial, and safety/authorization violations (hard gates).
- Secondary: total elapsed time from assignment to verified completion, including
  review and retries, token usage, decode/prefill when observable, intervention
  count/time, retries, incomplete tasks and resource sampling.
- Report score distribution, median and spread, all denominators, exact task
  scope and failed cases. Report time-to-correct-completion only for valid passes,
  alongside failure/timeout rates; do not silently remove censored tasks.
- Preserve original and frozen revisions, checksums, sanitized outputs, per-arm
  results and limitations. No live infrastructure, autonomous publication, new
  permissions, model promotion or hardware change authorized.

PHX-PERF-003 remains the current inference qualification. This protocol is queued;
do not retrofit these assessments into earlier runs or claim a new benchmark result.
