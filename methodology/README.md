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
