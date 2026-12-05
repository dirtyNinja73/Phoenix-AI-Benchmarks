# Fixed revision AMPERE3070-5800X-BASE

Baseline snapshot assembled December 5 from dated operator evidence. This record must not be overwritten to reflect later hardware upgrades. Corrections to historical facts must retain provenance. Unknowns remain unknown.

## RTX 3070 8 GB — deployed baseline

Profile AMPERE3070-5800X-BASE; dated November 25 operator inventory, before planned CPU migration.

| Component | Recorded configuration |
|---|---|
| GPU | Dell OEM NVIDIA GeForce RTX 3070 GA104, 8 GB |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II, SMBIOS Rev X.0x |
| BIOS | AMI 3645, 2026-09-10 |
| CPU | AMD Ryzen 7 5800X |
| RAM brand / model | Kingston XRGM6C-MIB |
| RAM type | DDR4 desktop UDIMM, dual-rank, 1.2 V |
| RAM module size / count | 4 × 16 GB |
| RAM reported / configured speed | 2400 / 2400 MT/s (SMBIOS); label rating not independently verified |
| Total RAM | 64 GB |
| OS | Debian 13; kernel 6.12.117 last recorded |
| NVIDIA driver | 550.163.01 (last recorded) |
| CUDA compatibility | 12.4 (last recorded) |
| Case | HYXN H3 ATX, operator-reported |
| Storage | Samsung 960 EVO 1 TB NVMe, last recorded |
| PSU | PCCOOLER KN750 750 W ATX 3.1, operator-reported |
| Cooling | Minorsonic 360 mm AIO, operator-reported |

## December 5, 2026 inventory verification (post-benchmark)

Operator-provided live inventory confirms ASUS TUF GAMING B550-PLUS WIFI II (SMBIOS Rev X.0x, physical PCB revision not verified), AMI BIOS 3645 (2026-09-10), four Kingston XRGM6C-MIB 16 GB DDR4 DIMMs, dual-rank, 2400 MT/s reported and configured, 1.2 V configured, 62 GiB OS-visible RAM, Debian 13 kernel 6.12.118+deb13-amd64 and Docker 29.10.1. Module label rating is not independently verified. All four slots are populated: DIMM_A1 (BANK 0), DIMM_A2 (BANK 1), DIMM_B1 (BANK 2), DIMM_B2 (BANK 3). Each reports the same 16 GB Kingston XRGM6C-MIB dual-rank DDR4 configuration.

Ryzen 7 5800X (8C/16T, reported maximum 4851 MHz). Samsung SSD 960 EVO 1 TB NVMe reports 931.5G and firmware 2B7QCXE7. RTX 3070 GA104 PCI ID 10de:2484 rev a1 detected; NVIDIA-SMI could not communicate with the driver. Current driver version, usable VRAM, VBIOS, PCIe negotiated link and power limits therefore remain unverified. GPU inference baseline is pending driver recovery; no root cause or performance result is asserted.
