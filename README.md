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

| Platform | CPU / RAM | Research focus | Publication status |
|---|---|---|---|
| [NVIDIA Tesla P40](hardware/nvidia/tesla-p40/README.md) | Ryzen 7 5700X / 64 GB DDR4 | Pascal compatibility and long-context inference | [Initial report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md) |
| [NVIDIA Tesla V100 SXM2](hardware/nvidia/tesla-v100-sxm2/README.md) | Xeon W-2225 / capacity pending | Hybrid inference and repurposed accelerator deployment | Planned |
| [NVIDIA RTX 3060 12 GB](hardware/nvidia/rtx-3060-12gb/README.md) | Ryzen 7 7745HX / 64 GB DDR5 | Throughput and speculative decoding | [8K throughput report](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md) |
| [NVIDIA RTX 3070 8 GB](hardware/nvidia/rtx-3070-8gb/README.md) | Ryzen 9 5900XT / 64 GB DDR4 | Smaller models and orchestration | [Hardware qualification; cooling open](results/nvidia/rtx-3070-8gb/hardware-qualification/2026-12-06/README.md) |
| [AMD BC-250](hardware/amd/bc-250/README.md) | Integrated platform / shared GDDR6 | Experimental repurposed hardware | AI inference planned |

See [methodology](methodology/README.md), [hardware profiles](hardware/README.md), [benchmark catalog](benchmarks/README.md), [results](results/README.md) and [contribution guide](CONTRIBUTING.md).

## Evidence standard

Configured context is not demonstrated input length. Throughput is not correctness. GPU power is not whole-system power. Comparisons across different workloads are descriptive, not controlled A/B tests. We publish failures and limitations alongside successes.

**Evidence before announcement. Progress over perfection.**

## License

Original repository code and content are licensed under the repository's [MIT License](LICENSE). Third-party models and software retain their respective licenses. Model weights are not distributed here.

## Throughput leaderboard

| GPU | Mean decode tok/s | Mean prefill tok/s | Report |
|---|---:|---:|---|
| Tesla P40 | 41.734 | 243.474 | [Dec 4](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md) |
| RTX 3060 | 27.007 | 134.572 | [Dec 5](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md) |

Matched prompt and model; different system configurations and GPU offloading. Not a GPU-only A/B.

## First research report — Pascal: A Second Life

- 41.734 tok/s measured short-prompt decode
- 130034 actual input tokens demonstrated
- 75/75 synthetic retrieval requests; 225/225 markers
- 38/38 native tool-selection and direct-answer requests across repeated tests

[Read the report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Summary-only evidence; no independent reproduction, live tool execution or production qualification claimed.

## The Phoenix Lore

Our AI rigs follow a naming convention inspired by the 1995 film *Hackers*. Our Tesla P40, however, earned a completely unrelated nickname: **Joel**. A conversation about NVIDIA's Pascal architecture wandered into Pedro Pascal's portrayal of Joel Miller in *The Last of Us*. Older hardware, resourcefulness, resilience and an apparent refusal to retire made the analogy irresistible. Joel is not part of the Hackers naming convention. Different universe. Same survival instinct. In our Phoenix timeline, Joel gets an alternate ending.

**Pascal architecture. Pascal attitude. Phoenix resurrection.** An unofficial cultural reference, with no franchise affiliation.

## Was the upgrade worth it?

We will compare the P40's Ryzen 7 5700X to the planned 5800X, and the RTX 3070's historical 5800X to the installed 5900XT. Did it make a difference? We shall find out. See [upgrade experiments](comparisons/README.md), [benchmark run template](methodology/benchmark-run-template.md) and [hardware change template](methodology/hardware-change-template.md). Initial RTX 3070 hardware qualification recorded; matched inference improvement not yet measured.

## December 8 research update: Cloudroom 64K

[Read the Tesla P40 Cloudroom 4-bit report](results/nvidia/tesla-p40/qwen4-35b-a3b-cloudroom/2026-12-08/README.md): Ryzen 7 5800X, 65536 allocated context, 61445 actual input on zero-new-swap retest, 26.225 decode tok/s, 18/18 synthetic markers across both attempts. Historical qualification and live promotion passed. Different model/CPU/workload from the leaderboard baseline; not a matched upgrade comparison.

## December 9 research update: GTX 1660 SUPER

[Matched PCIe slot and engine comparison](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md): 33.286 adaptive Strata, 24.964 deterministic Strata, 18.496 llama.cpp tok/s at Gen3 x16. Slot relocation improved deterministic throughput 42.90% with identical output. Separate 32-token/128-token workload from leaderboard; not directly comparable. V100 and semantic qualification pending.
