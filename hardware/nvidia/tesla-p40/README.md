# Tesla P40 — Pascal: A Second Life

![Joel — Pascal: A Second Life — AI-generated concept illustration](../../assets/tesla-p40-concept.jpg)

*Original AI-generated editorial artwork; illustrative only, not a photograph of the actual rig or evidence of its physical configuration.*

Baseline profile P40-5700X-20261204; operator-reported, prior to planned CPU changes.

| Component | Observed configuration |
|---|---|
| GPU | NVIDIA Tesla P40 nominal 24 GB; 23040 MiB reported usable |
| CPU | AMD Ryzen 7 5700X, 8 cores / 16 threads |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II |
| BIOS | 3645 (2026-09-10), verified Dec 4 |
| PCIe | Gen3 x16 under load, observed Nov 27 |
| RAM | 64 GB DDR4 installed class; 62 GiB reported |
| RAM brand / model | Kingston XRGM6C-MIB (Dec 5 SMBIOS) |
| RAM module size / count | 4 × 16 GB, dual-rank, 1.2 V (Dec 5) |
| RAM rated / configured speed | 2400 / 2400 MT/s reported/configured (Dec 5); physical label rating unverified |
| Secondary GPU | Quadro K620, excluded from model inference |
| OS | Debian 13, kernel 6.12.118+deb13-amd64 |
| Driver | 580.178.04; nvidia-smi reported CUDA compatibility 13.0 |
| Runtime | Containerized llama.cpp, pinned CUDA-capable image |
| Cooling | Thermalright Frozen Notte 360 Black ARGB V2; two AVC DBTB0428B2G 40 mm fans and 4-pin PWM hub, operator-reported |
| Case | Iota C70 BK Curve ARGB, owner-confirmed |
| PSU | PCCOOLER KN750 750 W, last recorded; supersedes earlier Super Flower 1300 W |
| GPU board vendor | Pending confirmation |
| Storage | ORICO 2 TB PCIe 4.0 NVMe clone from Samsung 960 EVO 1 TB; exact destination SKU pending |

See [test report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Hardware identifiers, network configuration and unrelated services deliberately omitted. The reported CUDA compatibility version is not proof of the container toolkit version.

## Verified memory layout

![Logical diagram of four populated DDR4 DIMM slots](../../assets/asus-b550-dimm-layout.svg)

*Based on December 5 SMBIOS inventory. Logical schematic, not a physical motherboard map.*

## Rig photos

> Photo placeholder: exterior, interior/cooling, GPU installation. Use original photographs after privacy and metadata review.

## Upcoming upgrade

Owner-confirmed target: Ryzen 7 5800X, transferred after successful RTX 3070 migration to Ryzen 9 5900XT. Retain the 5700X baseline and finish pending original-CPU long-input qualification before the swap. Test matched workloads, including prompt processing and decode; CPU benefit is not assumed. No installation or performance gain is asserted. See [upgrade comparison plan](../../../comparisons/README.md).

## Revision history

Earlier P40 deployment on MINISFORUM was followed by an ASUS PRIME B550-PLUS AC-HES / Ryzen 5 5500F build. November 9 records list Kingston 4 × 16 GB DDR4-2666 2Rx8 (identifiers XMP4-2666-UB1-11 and 9995598-018.A00G), but the board/CPU were later replaced. These identifiers are historical, not verified for the December configuration.

November 26–December 4: ASUS TUF B550 / 5700X / 64 GB / ORICO 2 TB, BIOS 3645, P40 and secondary K620; subsequent power supply swap reported. See [fixed benchmark revision](revisions/P40-5700X-20261204.md). Preserve this revision when CPU changes.

## December 5, 2026 inventory verification (post-benchmark)

Operator-provided live inventory confirms ASUS TUF GAMING B550-PLUS WIFI II (SMBIOS Rev X.0x, physical PCB revision not verified), AMI BIOS 3645 (2026-09-10), four Kingston XRGM6C-MIB 16 GB DDR4 DIMMs, dual-rank, 2400 MT/s reported and configured, 1.2 V configured, 62 GiB OS-visible RAM, Debian 13 kernel 6.12.118+deb13-amd64 and Docker 29.10.1. Module label rating is not independently verified. All four slots are populated: DIMM_A1 (BANK 0), DIMM_A2 (BANK 1), DIMM_B1 (BANK 2), DIMM_B2 (BANK 3). Each reports the same 16 GB Kingston XRGM6C-MIB dual-rank DDR4 configuration.

Ryzen 7 5700X (8C/16T, reported maximum 4663 MHz). ORICO NVMe reports 1.9T and firmware SN23387; exact retail SKU pending. Tesla P40: PCI ID 10de:1b38 rev a1, VBIOS 86.02.23.00.01, Gen3 x16, 23040 MiB, 250 W configured/default limit. Quadro K620: PCI ID 10de:13bb rev a2, VBIOS 82.07.7A.00.1A, 2048 MiB, Gen1 x1 at capture (device maximum Gen2 x16), 30 W configured/default limit. Both report driver 580.178.04. Case confirmed as Iota C70 BK Curve ARGB. Planned case-fan additions/swaps should be logged as a separate cooling revision before comparison. This capture does not independently prove every setting was identical during prior tests.

## December 8 CPU revision

Live CPU inventory verifies Ryzen 7 5800X (8C/16T), 62 GiB OS-visible RAM and P40 driver 580.178.04. [Cloudroom 64K report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b-cloudroom/2026-12-08/README.md) is a distinct model campaign; retain the original 5700X profile for matched testing. Inference acceptance does not close separate hardware memory qualification or establish CPU performance improvement.

## Post-promotion follow-up

December 8 subsequent inventory confirmed the qualified Cloudroom 64K runtime healthy approximately one hour after promotion and the model mount read-only. [Cloudroom report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b-cloudroom/2026-12-08/README.md). Independent bootable memory validation and matched CPU comparison remain separate; no NIC performance claims.

## December 9 MTP campaign (5800X revision)

[Speculative decoding report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-09-mtp/README.md): Gen3 x16, 8K context, external D3 67.692 tok/s five-run mean; peak VRAM 20065 MiB and 44 C. Separate matched workload; semantic nonregression bounded, absolute correctness and exact coding gate failed, host reclamation unresolved. No hardware change or production promotion in this campaign.

## December 19 native Strata checkpoint

5800X revision, 64 GB nominal RAM, driver 580.178.04, CUDA12 engine 0.1.84. [Benchmark report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-19-strata/README.md): 29,973 actual input, 42.0 decode tok/s, peak 13,425 MiB used; 10,240 experts retained through full KV allocation. No CPU-only comparison, hardware promotion or sustained thermal qualification.
