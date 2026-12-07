# RTX 3070 — hardware qualification and thermal abort

See the [dated hardware revision](../../../../../hardware/nvidia/rtx-3070-8gb/revisions/AMPERE3070-5900XT-20261206.md) for configuration, observed measurements, limitations and recovery gates. Initial CPU, storage and link checks passed; the GPU Burn test stopped at the project thermal limit and is not a sustained stability pass. Inference performance is pending. No raw evidence is distributed.

## Evening stock-driver retest and staging

Operator-reported December 6, 2026; not independent reproduction. After fresh Debian 13 installation, NVIDIA open kernel module 620.70.10 and reported CUDA UMD 13.5 were verified. No previous GPU unlock module or parameter was present. New OS and driver are multiple changed variables, not a controlled driver-only A/B.

| Test | Observation |
|---|---|
| Fan 0 at 75% target for 20 s | 0% / 0 RPM throughout |
| Fan 1 at 75% target for 20 s | Reached 75% / 3038 RPM |
| Automatic control | Restored on both controllers |
| Earlier 100 W stress attempt | Exit 127 before workload: incorrect executable invocation; original 220 W limit restored |
| Final idle | 31°C, 12 W, 21 MiB of 8192 MiB, no GPU processes |

A fan or its control path is suspected; exact cause unverified. No replacement installed or sustained thermal pass. Both Qwen4 model shards verified and pinned runtime image staged. The planned 8K comparison uses the same request as the RTX 3060 reference (512 output tokens, zero temperature, seed 42, uncached, one warmup and five measured runs). GPU layer count remains unset for 8 GiB; the 24-layer RTX 3060 configuration is not presumed safe. No RTX 3070 throughput claim or leaderboard addition. Compute remains held until physical cooling replacement, independent fan verification and staged supervised thermal qualification pass.
