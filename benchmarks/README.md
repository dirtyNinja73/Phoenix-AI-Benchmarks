# Benchmark catalog

Versioned, reproducible scripts will cover throughput, structured output, context retrieval, tool calling, sustained load and power measurements. Test fixtures must be synthetic. Scripts must not execute arbitrary model-generated commands or access live infrastructure.

## Available scripts

- [BENCH-001 throughput](throughput/bench_001.py): reconstructed from documented settings; requires an isolated 8K server.
- [BENCH-004B tool selection](tool-calling/bench_004b.py): sanitized adaptation; requires an isolated 128K server. No tool execution.

Example: `python3 benchmarks/throughput/bench_001.py --out raw-evidence/bench-001-run1`. Create a new output directory per run. Scripts not independently rerun on hardware. Review all output before sharing.
