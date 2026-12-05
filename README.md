# Phoenix AI Benchmarks

**Old Silicon. New Purpose.**

Reproducible local AI research on consumer, legacy enterprise and repurposed hardware. We test what hardware can actually accomplish, not simply its advertised specifications.

## Research areas

- Inference throughput, prompt processing and latency
- Actual context retrieval and exact-match accuracy
- Structured output and native tool calling
- Simulated agent workflows, error handling and authorization boundaries
- GPU memory, power, temperature and sustained operation

## Research fleet

| Platform | Research focus | Publication status |
|---|---|---|
| NVIDIA Tesla P40 | Pascal compatibility and long-context inference | Results under publication review |
| NVIDIA Tesla V100 SXM2 | Hybrid inference and repurposed accelerator deployment | Planned |
| NVIDIA RTX 3060 12 GB | Throughput and speculative decoding | Planned publication |
| NVIDIA RTX 3070 8 GB | Smaller models and orchestration | Planned publication |
| AMD BC-250 | Experimental repurposed hardware | Planned |

See [methodology](methodology/README.md), [hardware profiles](hardware/README.md), [benchmark catalog](benchmarks/README.md), [results](results/README.md) and [contribution guide](CONTRIBUTING.md).

## Evidence standard

Configured context is not demonstrated input length. Throughput is not correctness. GPU power is not whole-system power. Comparisons across different workloads are descriptive, not controlled A/B tests. We publish failures and limitations alongside successes.

**Evidence before announcement. Progress over perfection.**

## License

Original repository code and content are licensed under the repository's [MIT License](LICENSE). Third-party models and software retain their respective licenses. Model weights are not distributed here.
