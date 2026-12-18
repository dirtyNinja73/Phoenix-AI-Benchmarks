# Structured agent qualification experiment

Date: 2026-12-18

## Purpose

Evaluate schema-constrained generation for evidence-based engine recommendations. This is an agent reporting experiment, not a new engine performance benchmark.

## Results

| Revision | Required fields | Structural result | Semantic result |
| --- | --- | --- | --- |
| Baseline | 12/12 | PASS | FAIL |
| Prompt reconciliation | 3/12 | FAIL | FAIL |
| Schema-constrained | 12/12 | PASS | FAIL |

A synthetic conflicting-prompt schema probe passed nine checks.
Offline relay and schema tests passed 13/13 and 21/21 respectively.
The constrained operational run passed 19/19 execution checks and
all 12 required fields with zero schema errors. One inference request
took 66 seconds, with 4584 prompt tokens and 1946 completion tokens.
No production promotion occurred.

## Lessons

Schema constraints enforce structure, not truth. The agent correctly
rejected a research candidate with an individual semantic regression
despite equal aggregate accuracy, but omitted a persistent coding
defect and misinterpreted an entity. Independent review scored four
gates pass, six partial and two fail.

Keep completion, correctness, repeatability and performance distinct.
Preserve comparison-arm counts, provenance and authorization boundaries.
Independently validate raw responses before semantic review.

## Proposed next experiment

Extract one structured record per evidence identifier, validate coverage
and factual accuracy, then synthesize the decision in a separate
constrained inference request. Test on an unseen assignment before
expanding authority.

These individual runs do not establish general reliability.
Raw operational logs, internal topology, credentials and private agent
configuration are intentionally excluded.
