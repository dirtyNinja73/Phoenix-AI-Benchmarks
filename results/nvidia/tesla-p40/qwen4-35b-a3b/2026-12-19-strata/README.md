# Tesla P40 — Native Strata Compact, 32K and conversation-cache qualification

Date: 2026-12-19. Campaign: PHX-STRATA-001 (A–G, through G-R1). Operator-observed summary from console evidence; no independent reproduction, raw private logs or weights distributed.

## Configuration

| Component | Observed |
|---|---|
| GPU | Tesla P40 nominal 24 GB, 23040 MiB reported total, compute capability 6.1 |
| CPU / RAM | Ryzen 7 5800X, 64 GB nominal DDR4 |
| PCIe | Gen3 x16 under load |
| Driver | 580.178.04 (nvidia-smi compatibility CUDA 13.0; engine actually CUDA 12) |
| Strata / engine | 0.2.35 (build 0.1.85) / 0.1.84 CUDA12 |
| Model | Qwen4-35B-A3B Compact, PLE Q4, INT8 KV |
| Native MTP | Updated PTQ sidecar, spec 3, engine long-context threshold 3072 |
| Context / concurrency | 32768 / 1; prefill chunk 4096; elastic KV |
| Deployment | Isolated container; production Ollama temporarily stopped, restored to 0.40.21 after each inference run |

Pinned container image ID: `sha256:f350e8e290e08e38d7f708bcc0630c253dcd051635ef87cf548545acaab15a69`. GPU driver left unchanged. CUDA12 engine selected for Pascal rather than inferring runtime from nvidia-smi.

## Preparation and qualification history

- D: model weights verified; first setup failed because tokenizer files were missing beside the model. Disk and RAM were not the diagnosed cause. Official tokenizer files were staged with pinned revision and checksums.
- D-R3: model loaded and served successfully; a benchmark shell/Python stdin error prevented measurement. D-R4/R5: corrected harness, three measured runs; median decode 34.9, prefill 78.7, end-to-end 31.7841 tok/s; 19/53 speculative proposals accepted (lookup/engine baseline, not native MTP).
- E: native MTP sidecar checksum mismatch was identified as the original published revision, not proven file corruption. Updated PTQ sidecar staged in candidate only; original preserved. Prior reported native MTP short-prompt median 43.3 tok/s (+24.1% versus D median; separate short test, not long-context matched comparison).
- F: six fresh synthetic retrieval prompts, 256 output tokens each, one measurement per depth, all zero cached tokens. Two separate 32-output-token streaming latency probes.
- G: six cold/active/parked retrieval requests at approximately 8K and 24K, with separate priming and switching requests. Original combined qualification **FAIL** (exit 2); subsequent deterministic seed reconciliation established 6/6 correct reference values, 2/6 exact requested formatting, 4/4 cache reuse, both cold controls uncached. No rewrite of original failure.

## F: actual context-depth sweep

| Input tokens | Prefill tok/s | Decode tok/s | MTP accepted % | Retrieval | Elapsed s |
|---:|---:|---:|---:|---|---:|
| 1014 | 307.2 | 45.3 | 64.78 | PASS | 8.956 |
| 4092 | 307.8 | 43.5 | 76.16 | PASS | 19.186 |
| 8172 | 304.7 | 43.3 | 76.67 | PASS | 32.735 |
| 16374 | 301.9 | 41.0 | 67.30 | PASS | 60.492 |
| 24573 | 300.2 | 41.8 | 71.15 | PASS | 87.979 |
| 29973 | 298.4 | 42.0 | 72.26 | PASS | 106.579 |

Median prefill 303.3 tok/s; median decode 42.65 tok/s; weighted MTP 709/1001 (70.8292%). At deepest input, prefill took 100.4594 seconds. End-to-end rate was 2.402 output tok/s including prefill. 6/6 strict retrieval, and all prompt targets within 5%. Maximum observed input 29,973; configured 32,768 is not a claim of testing every possible input length. Streaming probes: 1010 input / 32 output, 3.4082 s first content, 59.4 decode tok/s; 29,973 input / 32 output, 100.458 s first content, 51.9 decode tok/s. Short streaming rates are not equivalent to the 256-output-token rates.

## F-R1: resource evidence

459 one-second telemetry samples: peak 13,425 MiB used, minimum 9,482 MiB reported free, median utilization 100%, median/peak core temperature 53/54 C, median/peak power 166.73/265.43 W. One sampled reading exceeds reported 250 W cap; no sustained over-limit claim, no VRM or memory thermal measurement, and GPU power is not whole-system power. No power or cooling changes made. Engine logged KV expansion 16,384 -> 24,576 -> 32,768 cells (0.21 -> 0.30 -> 0.39 GiB) from free VRAM with zero expert slots relinquished, 10,240/10,240 held. Expert cache 8 GiB, MTP layer 391 MiB.

## G/G-R1: conversation cache

| Depth target | Arm | Actual input | Cached | Newly processed | First content s | Reduction vs cold | Reference | Exact format |
|---:|---|---:|---:|---:|---:|---:|---|---|
| 8192 | cold | 8151 | 0 | 8151 | 26.6533 | — | PASS | PASS |
| 8192 | active | 8154 | 8121 | 33 | 0.4517 | 98.3053% | PASS | FAIL |
| 8192 | parked | 8152 | 8119 | 33 | 0.4945 | 98.1447% | PASS | PASS |
| 24576 | cold | 24553 | 0 | 24553 | 81.8295 | — | PASS | FAIL |
| 24576 | active | 24552 | 24519 | 33 | 0.4558 | 99.4430% | PASS | FAIL |
| 24576 | parked | 24554 | 24521 | 33 | 0.5147 | 99.3710% | PASS | FAIL |

Engine explicitly restored parked snapshots of 8119 tokens in 19.2 ms and 24521 tokens in 38.3 ms. The measured end-to-end first-content latencies include other processing. Cache reuse ~99.60% at 8K and ~99.87% at 24K. Exact-format failures used AUDIT_REFERENCE= instead of KEY= while preserving the complete expected value. Seed-derived reference values were independently checked; no additional inference required for reconciliation. One comparison per arm, unique fixtures with close token depths, not repeated matched identical-prompt trials. No SSD tier configured. Cache reuse requires stable prefixes; not yet a measured Hermes/BYTE improvement.

## Provenance and next gates

Official weights: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata

| Artifact | SHA-256 |
|---|---|
| Compact | 57bd0ebba1813cbbc0677803fe63ea35a09bb6131273da765a8a2dde979a4829 |
| PLE Q4 | 2d98fe1c307fa80497dfc5e10ac47afddee0154a210f420431fe51831cda2c60 |
| Updated native MTP PTQ | 33251c4b0d37c7f1daae070c85d27636310a097a7353f5595f6e9114a4632248 |

Tokenizer revision 376323f6e754e7d48e2d3c002fde0f61c8896c0e; updated sidecar revision be0314cb8e869650794a139c336a62af475ec561.

Planned H-A: original Balanced v2 pack (22.64 decimal GB file), pin https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/commit/11e588bd3789dd4c6853b4bdb1fd8a70325989d3, SHA-256 8f2ee55fe78b42653909e2d21caa8a120e7e9cf055b4af30506b2beca1340be7. Staging script supplied; download and validation not yet reported. V3 QAT packs published separately; compatibility unverified. Do not infer GPU residency from storage file size.

Next: isolate Balanced with same engine/PLE/MTP settings; matched performance and coding/structured output comparisons; extended context; real agent workload and sustained stability. No production promotion, no change to historical leaderboard and no global completion-slot change. 

[Machine-readable summary CSV](summary.csv).
