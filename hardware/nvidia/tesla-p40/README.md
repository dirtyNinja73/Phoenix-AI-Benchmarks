# Tesla P40 — Pascal: A Second Life

Baseline profile P40-5700X-20261204; operator-reported, prior to planned CPU changes.

| Component | Observed configuration |
|---|---|
| GPU | NVIDIA Tesla P40 nominal 24 GB; 23040 MiB reported usable |
| CPU | AMD Ryzen 7 5700X, 8 cores / 16 threads |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II |
| BIOS | 3645 (2026-09-10), verified Dec 4 |
| PCIe | Gen3 x16 under load, observed Nov 27 |
| RAM | 64 GB DDR4 installed class; 62 GiB reported |
| RAM brand / model | Kingston FURY (owner-reported Nov 26); exact current DIMM part number pending |
| RAM module size / count | 4 × 16 GB, owner-reported Nov 26 |
| RAM rated / configured speed | 2666 MT/s historical rating, 2400 MT/s last reported configured; recheck current DIMMs |
| Secondary GPU | Quadro K620, excluded from model inference |
| OS | Debian 13, kernel 6.12.118+deb13-amd64 |
| Driver | 580.178.04; nvidia-smi reported CUDA compatibility 13.0 |
| Runtime | Containerized llama.cpp, pinned CUDA-capable image |
| Cooling | Thermalright Frozen Notte 360 Black ARGB V2; two AVC DBTB0428B2G 40 mm fans and 4-pin PWM hub, operator-reported |
| Case | Iota C70 BK Curve ARGB, operator-reported (C70 branding to confirm) |
| PSU | PCCOOLER KN750 750 W, last recorded; supersedes earlier Super Flower 1300 W |
| GPU board vendor | Pending confirmation |
| Storage | ORICO 2 TB PCIe 4.0 NVMe clone from Samsung 960 EVO 1 TB; exact destination SKU pending |

See [test report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Hardware identifiers, network configuration and unrelated services deliberately omitted. The reported CUDA compatibility version is not proof of the container toolkit version.

## Rig photos

> Photo placeholder: exterior, interior/cooling, GPU installation. Use original photographs after privacy and metadata review.

## Upcoming upgrade

Ryzen 7 5800X is planned after the RTX 3070 CPU migration succeeds. Retain this 5700X baseline and test matched workloads. No installation or performance gain is asserted.

## Revision history

Earlier P40 deployment on MINISFORUM was followed by an ASUS PRIME B550-PLUS AC-HES / Ryzen 5 5500F build. November 9 records list Kingston 4 × 16 GB DDR4-2666 2Rx8 (identifiers XMP4-2666-UB1-11 and 9995598-018.A00G), but the board/CPU were later replaced. These identifiers are historical, not verified for the December configuration.

November 26–December 4: ASUS TUF B550 / 5700X / 64 GB / ORICO 2 TB, BIOS 3645, P40 and secondary K620; subsequent power supply swap reported. See [fixed benchmark revision](revisions/P40-5700X-20261204.md). Preserve this revision when CPU changes.
