# Tesla V100 SXM2 — mechanical assembly checkpoint

![Volta — Planned Research Platform — AI-generated concept illustration](../../assets/tesla-v100-concept.jpg)

*Original AI-generated editorial artwork; illustrative only, not a photograph of the actual rig or evidence of its physical configuration.*

**Not deployed or qualified.** Planned Dell Xeon workstation with exact motherboard/workstation model pending verification, Xeon W-2225, V100 SXM2 16 GB HBM2, external PCIe adapter and 240 mm GPU AIO. Eight SK hynix HMAA8GR7CJR4N-XN 64 GB DDR4-3200 ECC registered 2Rx4 RDIMMs are available (historical inventory); 512 GB is a theoretical target, not confirmed supported or installed capacity. Actual supported RAM speed and configuration, case, driver and OS are pending. Verify adapter power and cooling compatibility before energizing.

> Photo placeholder: assembled platform, adapter and cooling (after deployment and privacy review).

Research question: how does memory-rich CPU-assisted inference on a converted Volta accelerator compare with Pascal/Ampere platforms? No benchmark or performance claim yet.

## December 9 platform reconciliation (pre-V100)

The workstation is now verified as Dell Precision 5820, Xeon W-2225 4C/8T, 8 × 64 GiB ECC RDIMM (512 GiB installed, 503 GiB OS-visible), configured 2934 MT/s, Debian 13. Temporary GTX 1660 SUPER 6 GiB passed short-workload inference with custom CUDA12.4; loaded PCIe Gen3 x16 verified after slot relocation. [Pre-V100 hardware profile](../gtx-1660-super/README.md) and [regression report](../../../results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md). Earlier target-capacity statements are historical. V100 itself remains uninstalled/unqualified; adapter, cooling, power, SM70 inference, sustained stability and correctness gates remain open.

## December 16 hardware checkpoint

Carrier and host adapter received; module mounted, die contact and initial AIO pump/radiator fan operation operator-confirmed. See [hardware report and diagrams](../../../results/nvidia/tesla-v100-sxm2/hardware-qualification/2026-12-16/README.md) for component identifiers, wiring, cooling, host compatibility and open electrical gates. Dell Above 4G MMIO enabled; K420 POST-only display role intended. V100 disconnected at last confirmed checkpoint, not electrically qualified or benchmarked. Earlier planning statements are historical.
