# GTX 1660 SUPER 6 GiB — temporary hybrid inference accelerator

Profile GTX1660S-X8-20261209 and GTX1660S-X16-20261209. Operator-observed hardware: Dell Precision 5820, Intel Xeon W-2225 (4C/8T), 512 GiB ECC DDR4 RDIMM (8 × 64 GiB, configured 2934 MT/s), 503 GiB visible, 1 TB NVMe, Debian 13 kernel 6.12.121+deb13-amd64, proprietary NVIDIA 550.163.01, CUDA 12.4. GPU SM75, 6144 MiB, 130 W reported power cap. Original upstream root port electrically x8; moved to SLOT2, verified Gen3 x16 under inference. No other deliberate hardware change. No raw device IDs, network identifiers or serial numbers published.

Both custom CUDA12.4 inference engines passed actual computation. The full AVX512 Strata expert path requires VBMI, absent on this CPU; AVX2 fallback used. No claims about sustained thermal stability or production readiness. This temporary GPU is the regression reference before the planned V100 migration; V100 not installed or tested.

[Matched benchmark](../../../results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md)

## Commissioning notes

Operator reported initial intermittent POST symptoms during DIMM population tests, eventual successful boot with all eight RDIMMs and a passing RAM diagnostic. Exact diagnostic coverage and root cause are not established; BIOS update deferred. No claim of sustained memory qualification. Preserve the temporary accelerator baseline before V100 conversion.
