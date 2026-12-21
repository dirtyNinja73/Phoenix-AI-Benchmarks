# Benchmark catalog

Versioned, reproducible scripts will cover throughput, structured output, context retrieval, tool calling, sustained load and power measurements. Test fixtures must be synthetic. Scripts must not execute arbitrary model-generated commands or access live infrastructure.

## Available scripts

- [BENCH-001 throughput](throughput/bench_001.py): reconstructed from documented settings; requires an isolated 8K server.
- [BENCH-004B tool selection](tool-calling/bench_004b.py): sanitized adaptation; requires an isolated 128K server. No tool execution.

Example: `python3 benchmarks/throughput/bench_001.py --out raw-evidence/bench-001-run1`. Create a new output directory per run. Scripts not independently rerun on hardware. Review all output before sharing.

## Planned workload catalog

[PHX-PERF-003](../methodology/PHX-PERF-003-workload-qualification.md) defines CHAT, DOC, JSON, CODE, REASON, CTX, AGENT and PAR fixture IDs. Scripts and reviewed frozen fixtures remain to be authored and executed; do not treat the catalog as an implemented harness.

## Queued Cascade-3 workloads

[PHX-NEM-001](../methodology/PHX-NEM-001-cascade-3-qualification.md) proposes additional repair and log-analysis fixtures after PHX-PERF-003; fixture implementations and execution are pending.
