# RTX 3070 8 GB — deployed platform

![Crash-n-burn — The Ampere Experiment — AI-generated concept illustration](../../assets/rtx-3070-concept.jpg)

*Original AI-generated editorial artwork; illustrative only, not a photograph of the actual rig or evidence of its physical configuration.*

Current revision: [AMPERE3070-5900XT-20261206](revisions/AMPERE3070-5900XT-20261206.md). CPU, storage and 10GbE installation verified; GPU thermal investigation open. The table summarizes the current known configuration; unchanged components are carried forward from the December 5 inventory.

| Component | Recorded configuration |
|---|---|
| GPU | Dell OEM NVIDIA GeForce RTX 3070 GA104, 8 GB |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II, SMBIOS Rev X.0x |
| BIOS | AMI 3645, 2026-09-10 |
| CPU | AMD Ryzen 9 5900XT (16C/32T) |
| RAM brand / model | Kingston XRGM6C-MIB |
| RAM type | DDR4 desktop UDIMM, dual-rank, 1.2 V |
| RAM module size / count | 4 × 16 GB |
| RAM reported / configured speed | 2400 / 2400 MT/s (SMBIOS); label rating not independently verified |
| Total RAM | 64 GB |
| OS | Debian 13; kernel 6.12.118+deb13-amd64 (Dec 5) |
| NVIDIA driver | 620.70.10 stock open kernel module (Dec 6 evening; prior 590.48.01 historical) |
| CUDA compatibility | 13.5 UMD reported by NVIDIA-SMI (Dec 6 evening) |
| Case | Replacement smoked-window case from Micro Center; exact model pending |
| Storage | Samsung 960 EVO 1 TB NVMe, firmware 2B7QCXE7 (Dec 5) |
| PSU | Rosewill VMG 750 W 80 Plus Gold, fully modular; operator-reported |
| Cooling | Existing Minorsonic 360 mm AIO and case fans retained; operator-reported |
| Network | Intel X540-AT2 dual-port 10GbE, one port verified at 10 Gb/s |

## Verified memory layout

![Logical diagram of four populated DDR4 DIMM slots](../../assets/asus-b550-dimm-layout.svg)

*Based on December 5 SMBIOS inventory. Logical schematic, not a physical motherboard map.*

## Rig photos

> Photo placeholder: exterior, interior/cooling, GPU installation. Review photos and metadata before publishing.

## Historical upgrade plan

Historical owner-confirmed target: Ryzen 9 5900XT (16 cores / 32 threads), now installed and verified December 6. This rig receives the new CPU first; after validation its released Ryzen 7 5800X transfers to the Tesla P40 platform. Additional cores are a stronger potential fit for CPU-heavy preprocessing, concurrent services and orchestration; effect on GPU-bound decode is unknown. Compare matched workloads before and after installation. See [upgrade comparison plan](../../../comparisons/README.md).

See [revision record](revisions/AMPERE3070-5800X-BASE.md). The original revision remains frozen; the December 6 revision supersedes its current-state claims.

## Historical December 5, 2026 inventory verification

Operator-provided live inventory confirms ASUS TUF GAMING B550-PLUS WIFI II (SMBIOS Rev X.0x, physical PCB revision not verified), AMI BIOS 3645 (2026-09-10), four Kingston XRGM6C-MIB 16 GB DDR4 DIMMs, dual-rank, 2400 MT/s reported and configured, 1.2 V configured, 62 GiB OS-visible RAM, Debian 13 kernel 6.12.118+deb13-amd64 and Docker 29.10.1. Module label rating is not independently verified. All four slots are populated: DIMM_A1 (BANK 0), DIMM_A2 (BANK 1), DIMM_B1 (BANK 2), DIMM_B2 (BANK 3). Each reports the same 16 GB Kingston XRGM6C-MIB dual-rank DDR4 configuration.

Ryzen 7 5800X (8C/16T, reported maximum 4851 MHz). Samsung SSD 960 EVO 1 TB NVMe reports 931.5G and firmware 2B7QCXE7. RTX 3070 GA104 PCI ID 10de:2484 rev a1 detected; NVIDIA-SMI could not communicate with the driver. Current driver version, usable VRAM, VBIOS, PCIe negotiated link and power limits therefore remain unverified. GPU inference baseline is pending driver recovery; no root cause or performance result is asserted.

## December 6 evening recovery

Fresh Debian 13 installation; stock NVIDIA open kernel module verified. Root ext4 915 GiB with 8 GiB swapfile. Independent fan test reproduced zero RPM on fan 0 at 75% target and fan 1 reached 3038 RPM. No sustained load qualified. Model and runtime staged, inference held pending cooling repair. See [updated qualification](../../../results/nvidia/rtx-3070-8gb/hardware-qualification/2026-12-06/README.md).
