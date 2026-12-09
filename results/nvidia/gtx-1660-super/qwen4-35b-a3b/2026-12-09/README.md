# GTX 1660 SUPER: PCIe slot relocation and two-engine comparison
2026-12-09 ET. Operator-observed summary evidence, not independent reproduction. Hardware [profile](../../../../../hardware/nvidia/gtx-1660-super/README.md). Reference ZC-1660-BASELINE-001; 30 measured runs, 3840 output tokens, six warmups, nine host-local evidence files checksum verified. No raw private logs or model weights distributed.

## Method
Same Qwen4-35B-A3B-UD-Q3_K_XL split source GGUF, 32 fixed input token IDs, 128 generated, 4096 allocated context, FP16 KV, greedy; one warmup plus five measured fresh processes per configuration. CPU affinity 0–7. Warm filesystem, no explicit cache drop. Strata prefill accounts for 31 input tokens versus llama.cpp 32. Prepared Strata pack preserves routed expert tensor bytes but rounds 302 compatibility BF16 conversions; same source is not identical numerical execution. No speculative drafts in Strata. PCIe moved x8 to SLOT2 x16; loaded Gen3 verified. Reboot and automatic adaptive scheduling are potential confounders.

## Results
| Engine configuration | x8 decode tok/s | x16 decode tok/s | Gain |
|---|---:|---:|---:|
| llama.cpp CPU-MoE | 18.293711 | 18.495721 | 1.10% |
| Strata adaptive | 32.054 | 33.286 | 3.84% |
| Strata deterministic | 17.470 | 24.964 | 42.90% |

| x16 metric | llama.cpp | Strata adaptive | Strata deterministic |
|---|---:|---:|---:|
| Prefill tok/s | 35.783413 | 44.288 | 35.176 |
| Decode CV % | 2.25147 | 1.88440 | 0.16173 |
| Peak VRAM MiB | 2858 | 5212 | 5212 |
| Peak GPU power W | 65.85 | 108.33 | 106.26 |
| Peak GPU temperature C | 57 | 64 | 63 |
| Peak CPU temperature C | 65 | 65 | 64 |
| Distinct measured output hashes | 1 | 5 | 1 |
| Loaded Gen3 x16 samples | 80/80 | 80/80 | 88/88 |

Adaptive +79.97%, deterministic +34.97% relative to tested x16 llama.cpp. Not an exhaustive ranking: llama.cpp CPU-MoE leaves considerable nominal VRAM available. Deterministic penalty reduced from 45.50% to 25.00%. All six deterministic Strata output sequences per width match one another across relocation; same for llama.cpp within its own engine. Different sequences across engines. AER unchanged, no matching kernel errors. Peak GPU power not energy per token or wall power.

Deterministic x8 single-run ring wait 48.877 ms vs x16 mean 33.5796 ms (-31.30%), same 2412 adaptive swaps and 3.28 PCIe expert reads/layer. Adaptive PCIe probe 6.2 → 7.6 GB/s; auto fraction 0.17 → 0.21. x16 expert cache population 8191.8 MB/s mean; not raw PCIe bandwidth. Wider link especially benefits GPU-computed cache misses. Adaptive retains CPU computation, so smaller gain is unsurprising.

## Reproduction configuration
- llama.cpp b12977, commit 1579b02545274244eb159d204218d8dfab37baf0, custom CUDA12.4.1 SM70/75 real; image ID sha256:e9ca4159e64f0fc4dc99a7aa3eb1e72dc2978745fe51afb09ac14b61b5147f98. --threads 8 --threads-batch 8 --ctx-size 4096 --batch-size 512 --ubatch-size 256 --parallel 1 --gpu-layers 99 --cpu-moe --flash-attn off --cache-type-k f16 --cache-type-v f16 --fit off. Native completion, temperature0, seed42, cache_prompt false, ignore_eos true.
- Strata 0.1.78 commit 3c18849d1ec6a9d737c05a691b0f339f502da6e5, CUDA12.4 SM61/70/75 real, portable q4_lite native experts. One local patch escapes literal printf percent (3% → 3%% in engine/src/program/generate.cpp); binary SHA256 62bea3c0920134d8a7802e8c7159f4b7871c7be6899b35c78406ee6b1e90bcee. --expert-cache auto --prefill 512 --max-context 4096 --kv fp16 --spec 2 --suffix-draft 0 --lookup-max-t 0 --vram-reserve-mib 512 --ple-io direct --max-new 128 --greedy; add --deterministic for that mode. No explicit MTP; STRATA_NO_ARENA_THP=1. 15.03 GiB resident arena, 1177 GPU slots, 1.73 GiB cache; uniform profile.
- Original shard SHA256 3ecae346a732f093669d01389afa4f2c3a2cf5cc0642a4fc58e4cc2733050967 and 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4.
- Exact input token IDs: 76131,14246,3150,220,15,15,15,15,15,25,717,58980,9017,4779,23014,11,17128,47785,11,5638,16126,11,3790,4906,11,321,2393,17509,13,13190,12448,14238
- Output SHA256 of compact JSON integer arrays: deterministic Strata 73b5578654a00a0a3fe38fdfeb4cb70fba10e07772b1776caa1018341511d559; llama.cpp eb0335729ecc819aee5fa9670b6f51489ce88e9576ffd0447bcd53e403ab5647.

## Negative findings and lessons
Upstream CUDA12.8.1 image enumeration failed; native libcuda preload enabled enumeration but actual inference failed unsupported PTX toolchain. Compatible pinned CUDA12.4 build resolved computation. Strata help segfault independent of GPU traced to unescaped printf percent, minimal patch resolved. Cloudroom 4-bit native pack rejected mixed gate/up quantization in five layers; alternative existing UD-Q3 accepted. Native pack requires spec>=2; zero speculative drafts verified rather than inferred from flag. AVX512 capability alone does not guarantee all required extensions. Physical connector length does not establish electrical width.

## Limitations and next gates
Short 32-token input / 128-token output workload only. Semantic quality, tool use, sustained thermals, actual long-context retrieval, partial expert offloading, RAM PLE and huge pages, tuned profiles and V100 not qualified. Separate Cloudroom llama.cpp CPU-MoE result 24.653 tok/s and 32000-token execution 13.184 decode tok/s use different model/workload; not compared directly. No production recommendation or GPU-only cross-platform ranking. Public summary reconstructed from operator captures; no independent rerun or raw evidence upload.
