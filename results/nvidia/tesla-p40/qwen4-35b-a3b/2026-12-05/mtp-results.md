# BENCH-005I — Tesla P40 MTP A/B/A qualification

Observed December 5, 2026. Strata 0.2.28, CUDA engine 0.1.75 (fourth version component: 1), Qwen4-35B-A3B Compact, 8192 context, PLE Q4, one Tesla P40, parallel 1, vision/effort off. Temperature 0, seed 42, three fixed prompts (technical documentation, Python generation, creative writing), five repeats each per phase, 512 output tokens each; separate warmup per phase. A1 and A2 disabled MTP/drafting, B forced MTP. 45/45 measured requests reached token cap with visible content; 23,040 generated tokens. All phases completed, exit 0, original inference service restored.

| Workload | A1 wall tok/s | B wall tok/s | A2 wall tok/s | Change vs mean controls | Draft accepted/proposed |
|---|---:|---:|---:|---:|---:|
| Documentation | 42.044 | 50.612 | 42.030 | +20.4% | 1420/2065 |
| Coding | 41.747 | 53.032 | 41.729 | +27.1% | 1485/1935 |
| Creative | 42.064 | 40.246 | 42.061 | -4.3% | 1100/2280 |
| Overall | 41.952 | 47.964 | 41.940 | +14.3% | 4005/6280 |

Controls differed by 0.012 tok/s (~0.029%). B native generation means 54.92, 58.5, 42.9 tok/s respectively; native and wall metrics are not interchangeable. API draft counters zero in both controls, positive with MTP on; combined acceptance 63.77%. Peak observed wall throughput 53.037 tok/s. Performance qualification passed, not production qualification: one fixed prompt per workload, deterministic repeats measure repeatability rather than generality, no correctness/equivalence assessment, telemetry energy comparison pending. No claims of universal acceleration. Creative regression is retained as a negative result. Text plan misleadingly labeled MTP on even in off plan; explicit flags and runtime counters establish actual comparison. Engine log capture missed the actual state-directory location; API counters provide evidence independent of engine logs. Next: offline compare raw outputs and phase telemetry, then diverse prompt and agent/tool-call qualification before operational routing.
