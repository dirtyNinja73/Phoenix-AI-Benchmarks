# BENCH-005F-MLOCK — PLE memory residency experiment

Date: 2026-12-05. Hardware: single Tesla P40 (SM 6.1), Ryzen 7 5700X, 64 GB DDR4-2400, Debian 13, NVIDIA 580.178.04. Strata terminal 0.2.28 (build 0.1.75 (fourth version component: 0)), engine 0.1.75 (fourth version component: 1) CUDA12, Qwen4-35B-A3B Compact 8K (int8 KV).

## Hypothesis and method

Test whether allowing the engine to lock its PLE lookup table in RAM improves warmed short-prompt inference. Raise only the experimental process's memory-lock limit from 8 MiB to 16 GiB via prlimit, then drop to an unprivileged account using setpriv before starting the launcher. No permanent system-wide limit change. Preflight showed 59 GiB available RAM. Same five-run harness (78 prompt tokens, 512 generated tokens each, no reasoning tokens or cached tokens in Strata). Requested MTP and drafting off; startup command had no explicit MTP switch, so independent confirmation of drafting state remains outstanding. Warm-up excluded.

## Results

| Metric | Earlier Compact | Memory locked |
|---|---:|---:|
| Mean wall tok/s | 41.524 | 41.533 |
| Mean native generation tok/s | 45.0 | 45.0 |
| Mean wall seconds | 12.330 | 12.328 |
| Wall tok/s SD | 0.002 | 0.004 |
| Runs reaching token limit | 5/5 | 5/5 |

Wall throughput change +0.022%, no meaningful gain. Native prompt throughput reported 83.1 tok/s per measured locked run. Same-session llama.cpp 128K Q3 reference: wall 41.576 tok/s, native 41.715 tok/s, 12.315 s; this is not a controlled engine-only comparison because quantization/context/cache differ.

## Validation

Actual engine soft/hard RLIMIT_MEMLOCK both 17179869184 bytes. VmLck 11250220 kB (~10.73 GiB), VmRSS 11697868 kB (~11.16 GiB), VmPin and VmSwap zero. Engine explicitly reported PLE table locked in RAM (10.7 GiB), 160003086 IQ4_NL rows, 10240 experts and 4095/4095 chunks resident in VRAM, no pinned host experts. Exit 0; baseline API healthy after cleanup.

## Interpretation

PASS for memory residency, no demonstrated throughput benefit. Locking protects pages from normal reclaim but behavior under RAM pressure and long-context workloads remains untested. Do not extrapolate this result to cold starts, other GPUs, or other workloads. No basis to permanently raise global memlock limits. Preserve the null result. Next: structured JSON and mock tool-call qualification, then long-context and drafting A/B.
