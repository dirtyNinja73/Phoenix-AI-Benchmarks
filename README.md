![Phoenix AI Benchmarks — Old Silicon. New Purpose.](assets/phoenix-banner.svg)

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
| NVIDIA Tesla P40 | Pascal compatibility and long-context inference | [Initial report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md) |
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

## First research report — Pascal: A Second Life

- 41.734 tok/s measured short-prompt decode
- 130034 actual input tokens demonstrated
- 75/75 synthetic retrieval requests; 225/225 markers
- 38/38 native tool-selection and direct-answer requests across repeated tests

[Read the report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Summary-only evidence; no independent reproduction, live tool execution or production qualification claimed.
