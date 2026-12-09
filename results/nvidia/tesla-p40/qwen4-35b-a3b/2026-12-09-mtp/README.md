# QWEN4-MTP-001: Tesla P40 speculative decoding, 2026-12-09

Status: performance evidence complete; semantic nonregression passed on a bounded suite; overall qualification FAILED. No production promotion.

## Platform and methodology

Ryzen 7 5800X, 64 GB nominal DDR4 (62 GiB OS-visible), Tesla P40, Debian 13 kernel 6.12.118+deb13-amd64, NVIDIA 580.178.04, PCIe Gen3 x16. llama.cpp b12977 (1579b0254), image ghcr.io/ggml-org/llama.cpp@sha256:e401af28fa80f68225d6190cec7e7d4c2743bb14cbfa0ec201a36abf12a4a620. Target Qwen4-35B-A3B-UD-Q3_K_XL split GGUF, original local weights retained. Updated external draft artifact: unsloth/Qwen4-35B-A3B-GGUF revision 3260a77d6f04ad2a5b227b1915b6a1d148140fad, MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf, 2006805984 bytes, SHA256 09ee7bbed8eb6e8108c4d5eadbfb34f24e899a74ebae65a6675e7b0d660d7cf6. External loading confirmed in logs; individual tensor selection not independently verified.

Common inference flags: `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -ngl 999 -fa on -c 8192 -ctk q8_0 -ctv q8_0 -np 1 -b 512 -ub 128 --reasoning off`. Disabled: `--spec-type none`; embedded MTP: `--spec-type draft-mtp --spec-draft-n-max N`; external adds `--model-draft <sidecar>`. Same 107-token coding prompt (Python thread-safe bounded priority task queue with tests), temperature 0, seed 42, cache_prompt false, stream false; 128-token warmup, five measured 512-token completions per session, all length-terminated. Nine sessions, 45 measured requests / 23040 generated tokens, nine excluded warmups. No generated code executed. Means are arithmetic per-request rates; runs 2–5 secondary only, never discard first run. Original and external sessions have differing initialization/cache conditions; no controlled cold-start comparison.

## Performance

| Mode/session | Mean tok/s | Runs 2–5 | CV % | Prefill tok/s | Wall s | Draft accepted/proposed | Peak VRAM MiB | Host swap-out pages |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| Disabled | 39.956 | 40.903 | 5.297 | 338.067 | 13.144 | n/a | 18123 | 0 |
| Embedded D1 | 55.959 | 57.790 | 7.316 | 323.018 | 9.515 | 1215/1335 | 18673 | 0 |
| Embedded D2 | 59.544 | 61.593 | 7.696 | 322.838 | 8.968 | 1489/2127 | 18675 | 0 |
| Embedded D3 | 54.703 | 54.715 | 0.093 | 322.284 | 9.682 | 1530/3075 | 18675 | 0 |
| External D1 | 57.034 | 57.051 | 0.099 | 323.164 | 9.299 | 1215/1335 | 20063 | 0 |
| External D1 repeat | 56.945 | 56.966 | 0.087 | 319.136 | 9.318 | 1215/1335 | 20063 | 0 |
| External D2 | 67.431 | 67.447 | 0.075 | 315.023 | 7.928 | 1605/1900 | 20065 | 0 |
| External D2 repeat | 67.204 | 67.480 | 0.923 | 276.369 | 8.023 | 1605/1900 | 20065 | 7767 |
| External D3 | 67.692 | 70.132 | 8.064 | 319.094 | 7.939 | 1781/2319 | 20065 | 0 |

D1 pooled ten-run mean 56.989; D2 pooled 67.317 (includes resource-failed repeat). D3 five-run mean +69.41% vs disabled; stabilized +71.46% vs stabilized disabled, peak single run 70.255. D3 vs first external D2 mean +0.39%, stabilized +3.98%, mean latency slightly longer. External D2 vs embedded D2 mean +13.25%, stabilized +9.51%; acceptance 84.47% vs 70.00%. External D3 acceptance 76.80% vs 49.76%, rejected proposals 538 vs 1545. D1 acceptance unchanged 91.01%; stabilized external D1 slightly slower. External D2/D3 consume 1390 MiB more peak VRAM than embedded same depth. External D3 minimum free 2842 MiB, peak 44 C / 159.07 W; D2 first 43 C / 160.65 W, repeat 43 C / 142.56 W. Power is sampled GPU power, not energy or system power. Depth, quantization, placement and cache conditions confound attribution to weights alone.

All measured outputs repeat within each session and match embedded same-depth reference for all 25 external measured requests. All speculative coding arms fail exact-disabled-output gate. Distinct hashes across depths do not establish semantic degradation or token-level equivalence. Coding fixture is truncated by output cap.

## Semantic testing

18 unique fixtures, three repeats per arm, exact archived request replay (temperature 0, seed 42, max_tokens 128, no cache, strict text/JSON scoring, stop finish). Earlier disabled vs embedded D1: 108 requests, both 48/54, 54/54 exact output pairs. Fresh disabled vs external D2/D3: 162 requests, all completed, historical control 54/54 exact matches; each candidate 54/54 exact control hashes, zero new regressions/improvements, 18/18 repeatable fixtures. Both campaigns total 270 measured semantic requests, not 270 unique tasks.

| Arm | Correct | Mean generation tok/s | Total request wall s | Accepted/proposed | Host swap-out pages | Resource gate |
|---|---|---:|---:|---|---:|---|
| Disabled | 48/54 | 39.687 | 22.291 | n/a | 11722 | FAIL |
| External D2 | 48/54 | 41.516 | 21.866 | 145/240 | 1494 | FAIL |
| External D3 | 48/54 | 44.485 | 21.756 | 138/306 | 0 | PASS |

All arms: arithmetic and code comprehension 6/9 each; logic, extraction, structured JSON and instruction following 9/9 each. MATH-02 (945-117)/9 expected 92, actual 87; CODE-03 sorted(set([3,1,4,1,5]))[2] expected 4, actual 2, every repeat. Absolute correctness FAIL; semantic nonregression PASS. No live tools tested. D3 short-request wall reduction 2.40% vs disabled despite +12.09% mean generation; short heterogeneous per-request rates are not aggregate throughput. Independent offline replay validation of 162 responses and request byte identity passed, checksum manifest verified. No general equivalence claim.

## Failures and limitations

Initial external D1 compatibility failed global zero-new-swap gate (70173 pages out, 274.11 MiB). Same container instrumented retest passed with zero new swap, 56.954 tok/s single smoke. One aborted retest: Docker HostConfig.OomKillDisable false vs null, normalized only after cgroup v2 and all other fields verified; another preflight aborted on four swap-in pages (16 KiB), no swap-out/reclaim. Subsequent 120 s idle observation passed. No kernel or swap tuning. D2 repeat global swap 7767 pages (30.34 MiB) during inference; process telemetry captured all global events, observed background process VmSwap growth and reclaim scans, experimental cgroup swap peak zero. Fresh semantic control itself swapped 11722 pages (45.79 MiB); D2 1494 pages (5.84 MiB), D3 zero. No observed container swap or OOM in latest semantic arms. Host-wide swap not exclusive to MTP; trigger unresolved. Lighter monitoring did not eliminate activity. Sequential arm order/cache confounds resource comparisons. Gates remain zero new host swap, zero container swap, >=2048 MiB free VRAM, <70 C, no OOM/runtime errors, exact reference and correctness independently evaluated. Failed runs preserved, not reclassified.

D3 preferred next experimental candidate, not production. Tool-call execution and deterministic verification, longer context, repeated/order-balanced resource tests and separate host reclamation RCA remain open. Existing qualified service restored after every completed live session, no promotion. Operator-provided terminal summaries and host-local manifests, not independent external reproduction; raw private logs and weights not distributed.

[Session-level CSV](summary.csv). Resource status denotes observed resource acceptance, not overall qualification.
