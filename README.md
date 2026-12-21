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
| [NVIDIA Tesla P40](hardware/nvidia/tesla-p40/README.md) | Ryzen 7 5800X / 64 GB DDR4 (Dec 19; historical 5700X baseline retained) | Pascal compatibility and long-context inference | [Initial report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md) |
| [NVIDIA GTX 1660 SUPER 6 GiB](hardware/nvidia/gtx-1660-super/README.md) | Dell Precision 5820 / Xeon W-2225 / 512 GiB ECC DDR4 | Hybrid CPU/GPU MoE, PCIe bandwidth and deterministic inference | [Pre-V100 baseline qualified](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md) |
| [NVIDIA Tesla V100 SXM2](hardware/nvidia/tesla-v100-sxm2/README.md) | Dell Precision 5820 / Xeon W-2225 / 512 GiB ECC DDR4 | Hybrid inference and repurposed accelerator deployment | [Mechanical assembly checkpoint; electrical HOLD](results/nvidia/tesla-v100-sxm2/hardware-qualification/2026-12-16/README.md) |
| [NVIDIA RTX 3060 12 GB](hardware/nvidia/rtx-3060-12gb/README.md) | Ryzen 7 7745HX / 64 GB DDR5 | Throughput and speculative decoding | [64K Strata report](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/README.md) · [Historical 8K report](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md) |
| [NVIDIA RTX 3070 8 GB](hardware/nvidia/rtx-3070-8gb/README.md) | Ryzen 9 5900XT / 64 GB DDR4 | Smaller models and orchestration | [Hardware qualification; cooling open](results/nvidia/rtx-3070-8gb/hardware-qualification/2026-12-06/README.md) |
| [AMD BC-250](hardware/amd/bc-250/README.md) | Integrated platform / shared GDDR6 | Experimental repurposed hardware | AI inference planned |

See [methodology](methodology/README.md), [hardware profiles](hardware/README.md), [benchmark catalog](benchmarks/README.md), [results](results/README.md) and [contribution guide](CONTRIBUTING.md).

## Latest research — December 19: 64K on a single RTX 3060

**Qwen4-35B-A3B Compact with Strata: 58,095 actual input tokens and 56.9 decode tok/s on a 12 GB GPU.**

| Metric | Observed result |
|---|---:|
| Configured context | 65,536 tokens |
| Long performance input / output | 58,095 / 256 tokens |
| Long performance prefill / decode | 1,924.6 / 56.9 tok/s |
| Short-prompt median decode at 64K | 59.8 tok/s |
| Short-prompt median change from 8K | −0.83% |
| Long retrieval | All three expected markers at 58,091 input tokens |
| Minimum sampled free VRAM | 526 MiB |
| Peak sampled temperature | 64°C |

The 16K, 32K and 64K bounded qualifications passed. The 8K test failed strict JSON formatting; a system instruction mitigated it in subsequent tests. Native model installation and explicit family selection resolved earlier preparation failures. The CUDA13 engine and model hashes are recorded, alongside elastic KV and expert-cache behavior.

[Full report](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/README.md) · [Benchmark CSV](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/summary.csv)

This is a separate native-model workload, not a matched comparison with the historical llama.cpp leaderboard. Full coding quality, general tool-call reliability and sustained stability are not yet qualified.

## December 16 research — Volta returns

**Tesla V100 SXM2 16 GB + 512 GiB ECC RAM: converting a server accelerator into a workstation inference platform.**

The next experiment builds on the qualified GTX 1660 SUPER baseline below. The Dell Precision 5820 now has a mechanically assembled V100 conversion using a TNS-SXM2-2P54S carrier, dual SlimSAS cables and a Thermalright Aqua Elite 240 AIO. The V100 is not yet electrically qualified or benchmarked.

```mermaid
flowchart TD
 H["Dell Precision 5820 / Xeon W-2225 / 512 GiB ECC"] -->|SLOT2, Gen3 x16 target| A["RTE162P54B-2UR host card"]
 A -->|Two numbered SlimSAS links| C["TNS-SXM2-2P54S carrier"]
 C --> V["Tesla V100 SXM2 / 16 GB HBM2"]
 P["950 W PSU / two independently rated harnesses proposed"] -.-> C
 F["240 mm AIO / heat spreader"] --> V
 H -->|SLOT4 proposed| Q["Quadro K420 / POST only"]
```

| Milestone | Status |
|---|---|
| Mechanical assembly and initial pump/fan test | Operator confirmed |
| Seven-item cooling preflight | Operator checklist complete; measured thermal validation pending |
| Above 4G MMIO | Enabled |
| Host driver and management recovery | NVIDIA 550 preserved; two failed services under investigation |
| Carrier power and standalone sequencing | HOLD |
| V100 enumeration, CUDA execution and benchmarks | Not tested |

**What we learned:** the spare display GPU was a Kepler K420 rather than a Maxwell K620. NVIDIA 550 rejects it, so the intended role is firmware POST only; coexistence with Volta has not been tested. The container toolkit was updated to 1.20.3 without replacing the driver or kernel. The report distinguishes proposed wiring from confirmed behavior and includes mechanical, connector, cooling and power diagrams.

[Read the complete VOLTA-001 progress report and diagrams](results/nvidia/tesla-v100-sxm2/hardware-qualification/2026-12-16/README.md) · [V100 hardware profile](hardware/nvidia/tesla-v100-sxm2/README.md)

No new leaderboard result. Electrical clearance, measured cooling and matched regression remain open.

## December 9 research highlight — 6 GiB VRAM, 512 GiB ECC RAM

**A repurposed Dell Precision 5820 running a 35B-class MoE model at 33.286 tokens/sec on a temporary GTX 1660 SUPER.**

The experiment investigates hybrid inference on a memory-rich workstation rather than treating GPU VRAM as the only usable model capacity.

### Test platform

| Component | Configuration |
|---|---|
| Workstation | Dell Precision 5820 Tower |
| CPU | Intel Xeon W-2225, 4 cores / 8 threads |
| System RAM | 512 GiB ECC DDR4 RDIMM (8 × 64 GiB), configured 2934 MT/s; 503 GiB OS-visible |
| GPU | NVIDIA GeForce GTX 1660 SUPER, 6 GiB VRAM |
| GPU interface | PCIe Gen 3 ×16, verified under load after relocation to SLOT2 |
| Storage | 1 TB NVMe |
| OS / kernel | Debian 13 / 6.12.121+deb13-amd64 |
| NVIDIA driver / runtime | 550.163.01 / custom CUDA 12.4 builds |
| Inference engines | llama.cpp b12977 and Strata 0.1.78 (local CLI fix) |
| Source model | Qwen4-35B-A3B-UD-Q3_K_XL |

### Matched short-prompt benchmark

| Inference configuration | Mean decode tok/s | Mean prefill tok/s | Peak VRAM MiB | Repeatable output |
|---|---:|---:|---:|---|
| **Strata adaptive** | **33.286** | **44.288** | 5212 | No |
| Strata deterministic | 24.964 | 35.176 | 5212 | Yes |
| llama.cpp CPU-MoE | 18.496 | 35.783 | 2858 | Yes |

All results above use PCIe Gen 3 ×16. Same source model and 32 input token IDs, 128 generated tokens, 4096 allocated context, FP16 KV, one warmup and five measured runs per configuration. Strata uses a prepared weight pack with documented compatibility conversions and counts 31 prefill tokens versus llama.cpp's 32; identical source does not imply identical arithmetic. No speculative drafts were proposed in the Strata tests. Output repeatability refers to the tested workload within each configuration, not semantic correctness.

Strata adaptive delivered **79.97% higher decode throughput**, and deterministic mode delivered **34.97% higher throughput**, than the tested llama.cpp CPU-MoE configuration. These are configuration-specific results, not an exhaustive engine ranking. This workload differs from the existing P40/RTX 3060 leaderboard, so it is reported separately.

### Was the PCIe upgrade worth it?

| Engine configuration | Gen 3 ×8 | Gen 3 ×16 | Decode improvement |
|---|---:|---:|---:|
| llama.cpp CPU-MoE | 18.294 | 18.496 | +1.10% |
| Strata adaptive | 32.054 | 33.286 | +3.84% |
| Strata deterministic | 17.470 | 24.964 | **+42.90%** |

Moving the existing GPU to an electrically ×16 slot cost no additional hardware. Deterministic Strata retained identical output sequences across relocation; reported ring wait fell from 48.877 ms (×8 single run) to 33.580 ms (×16 five-run mean). The larger gain is consistent with GPU expert transfers being more important in deterministic mode. The ×16 link was confirmed under load, PCIe AER counters were unchanged, and no matching kernel errors were reported.

### Why the 512 GiB RAM platform matters

Strata's measured resident expert arena was 15.03 GiB, with approximately 1.73 GiB of GPU expert cache (1177 slots). The host provides substantial headroom for CPU-resident experts and future PLE and memory allocation experiments, but RAM capacity is not equivalent to memory bandwidth or GPU VRAM. The tested Xeon's missing AVX512-VBMI extension selects the AVX2 expert fallback; no unsupported ISA was forced.

Separate Cloudroom 4-bit llama.cpp experiments reached 24.653 decode tok/s using CPU-MoE, and 13.184 decode tok/s at 32000 input tokens with a 32768-token allocation (single execution, not retrieval qualification). That model is not part of the matched UD-Q3 comparison; its mixed gate/up quantization was rejected by the Strata packer.

### Evidence and next steps

- 30 measured runs across six configurations, 3840 generated tokens, plus six warmups; nine host-local evidence files checksum verified.
- Peak GPU temperatures on ×16: 57°C llama.cpp, 64°C adaptive Strata, 63°C deterministic Strata. Short runs only.
- Custom CUDA 12.4 builds resolved an unsupported PTX toolchain failure; Strata's CLI segmentation fault was remediated with a minimal printf escape patch.
- Semantic correctness, sustained thermal stability, PLE direct/mmap/RAM, huge pages, partial expert offload, long-context Strata and Tesla V100 regression remain pending. The V100 has not been installed or benchmarked.

[Full research report](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md) · [Benchmark CSV](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/summary.csv) · [Hardware profile](hardware/nvidia/gtx-1660-super/README.md)

Operator-observed summary evidence; no independent reproduction, raw private logs or model weights distributed.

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

## December 9 research backlog — nvdriver and dual Ampere

[Proposed qualification plan](comparisons/nvdriver-dual-ampere-plan.md): RTX 3060 + RTX 3070 on the Dell workstation, stock versus experimental PCIe peer access. No deployment or benchmark results claimed; cooling, power, topology and compatibility gates remain open. No active completion-slot change.

## December 9: Pascal speculative decoding research

[QWEN4-MTP-001 report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-09-mtp/README.md): updated external D3 67.692 tok/s five-run mean (+69.41% vs matched disabled), 70.132 tok/s runs 2–5, 54/54 short semantic control matches for each of D2 and D3. 48/54 absolute correctness, coding exact-output gate FAIL, intermittent host swap documented. Separate 5800X/8K workload; do not mix with historical GPU leaderboard. No production promotion.

## December 9: GTX 1660 SUPER semantic qualification

[Three-way semantic and repeatability report](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-semantic/README.md) · [CSV](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-semantic/summary.csv). All three configurations improved from 8/12 to 12/12 strict passes with a prompt-only revision; 36/36 additional adaptive runs matched reference tokens. This closes the bounded short-fixture semantic gate listed above, not production or long-context qualification.

## December 9: GPT-OSS P40 GPU recovery and long-context regression

[Report](results/nvidia/tesla-p40/gpt-oss-20b/2026-12-09/README.md) · [CSV](results/nvidia/tesla-p40/gpt-oss-20b/2026-12-09/summary.csv). Ollama 0.40.21 CUDA 12 backend, 25/25 layers, 65536 allocated context, 55367 demonstrated input, 63/63 retrieval checks and 48 valid placement samples. CPU fallback timed out; restored GPU suite 237s wall. Separate model and workload from leaderboard; no controlled GPU-only speedup claim.

## December 9: GTX 1660 SUPER PLE memory qualification

[Report](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-ple/README.md) and [CSV](results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09-ple/summary.csv): 30 measured runs across direct, mmap and locked RAM; mmap selected as experimental baseline with comparable throughput, zero observed warm-cache host NVMe reads and 12/12 exact semantic/token matches. Supersedes PLE-pending status above. No production or long-context Strata qualification; separate from leaderboard.

## December 19 — Pascal native Strata and conversation cache

[Full P40 report](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-19-strata/README.md) · [CSV](results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-19-strata/summary.csv). Ryzen 7 5800X, CUDA12 engine 0.1.84, Compact + native MTP: 29,973 actual input tokens, 42.0 decode tok/s, 6/6 fresh retrieval; 24K first content 81.8295 s cold versus 0.4558 s active and 0.5147 s parked. Cache reuse 99.87%; 6/6 semantic references but 2/6 strict formatting in cache suite (original overall FAIL retained). 13,425 MiB peak VRAM; no production promotion or historical leaderboard change. Balanced staging planned.

## December 21 — Workload-aware inference research (in progress)

[PHX-PERF-003 qualification protocol](methodology/PHX-PERF-003-workload-qualification.md): matched MTP, KV precision, code/editing, actual context, reasoning effort and concurrency with correctness and end-to-end latency gates. RTX 3060 first; RTX 3070 subject to cooling clearance; P40 subject to resource/compatibility gates. Initial isolated execution reported; see latest checkpoint below. No new leaderboard results.

## December 21 — Cascade-3 specialist research (queued)

[PHX-NEM-001 qualification plan](methodology/PHX-NEM-001-cascade-3-qualification.md): hybrid architecture, estimated KV storage, candidate GGUFs and matched debugging/coding/context/mock-tool evaluation. After PHX-PERF-003; no new results or leaderboard changes.

## December 21 — Acceptance-first agent research (queued)

[PHX-QA-001 qualification protocol](methodology/PHX-QA-001-acceptance-first-qualification.md): compare no preliminary review, end review and reviewed frozen acceptance tests using matched synthetic tasks, independent holdouts, correctness and full time-to-completion. Proposed methodology only; no new results or leaderboard changes.

## December 21 — RTX 3060 MTP workloads and structured-output RCA

[PHX-PERF-003C report](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-mtp/README.md) · [PHX-JSON-001 protocol](methodology/PHX-JSON-001-structured-output.md). 36 measured requests, 24/36 strict passes; identical fenced JSON 0/9 raw parse, 9/9 diagnostic exact data. B1 native 68.910 tok/s, B2 70.152; short-fixture medians only. No production promotion or historical leaderboard change.

## December 21 — RTX 3060 structured-output qualification

[PHX-JSON-001 results](results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-21-json/README.md): 24/24 validator self-tests, 12/15 strict overall, 9/9 schema-constrained and 3/3 canaries. Embedded MTP 76.652 tok/s median, external 80.869; single fixture, 3 repeats per arm. 001D-A/B extended: 18/18 validator self-tests, 30/30 strict inference, 12/12 mock decisions; embedded MTP +17.84–29.71% decode, +90 MiB peak VRAM. 001D-C reasoning next; no production promotion or leaderboard change.


## 2026-12-21: PHX-PERF-003D-B/C expert-cache qualification

RTX 3060 12 GB, Qwen4-35B-A3B UD Q3_K_XL, pinned llama.cpp b13368 CUDA 13 engine, embedded MTP depth 1, CPU MoE, CPU cache sharing 0, 8192 configured context, F16 KV, zero reasoning budget. Only expert-cache capacity varied. B: ascending ladder, one request per fixture per arm, 20/20 strict. C: balanced four rounds, 16 isolated sessions and 80/80 strict, four repeats per fixture per arm. Operator-reported evidence manifest verification and exit 0; no actual tools or production promotion.

| Cache MiB | B mean decode t/s | C mean fixture median decode t/s | C mean fixture median prefill t/s | C sum fixture median wall s | Peak VRAM MiB | Min free MiB |
|---:|---:|---:|---:|---:|---:|---:|
|4096|64.55|64.747|167.795|14.933|7187|4722|
|5120|70.52|70.508|183.238|13.697|8209|3700|
|6144|75.19|75.232|198.407|12.764|9233|2676|
|7168|78.69|78.638|214.332|12.055|10257|1652|

C execution order E0/E1/E3/E2; E1/E2/E0/E3; E2/E3/E1/E0; E3/E0/E2/E1. All candidates 20/20 strict, zero reasoning output, 1084/1100 draft tokens accepted (98.55%) each, peak temperature <=53 C. E3 vs E0 +21.45% decode, +27.73% prefill, 19.27% lower combined median wall; E2 +16.19% decode and retains 1024 MiB more free memory than E3. E3 history median 85.879 t/s (not aggregate). Per-fixture decode CV at most 1.11%. B/C aggregate difference <0.31%. Mock policy agreement 32/32 in C is not live authorization. Actual prompts <=1039 tokens; no cache-hit telemetry, long-context or expanded-cache reasoning qualification. Sampled memory is not instantaneous peak guarantee. No automatic winner selection. Candidate profiles: CONTEXT 4096, BALANCED 6144, PERFORMANCE 7168 MiB. Avoid 8192 MiB cache under current 1024 MiB reserve. Next: 003D-D expanded correctness/reasoning, 003D-E CPU cache-miss sharing, 003D-F reconciliation; native tool-call qualification remains pending.
