# RTX 3060 12 GB — deployed baseline

![Crash-override — The Compact Contender — AI-generated concept illustration](../../assets/rtx-3060-concept.jpg)

*Original AI-generated editorial artwork; illustrative only, not a photograph of the actual rig or evidence of its physical configuration.*

Profile AMPERE3060-BASE-20261204; last-known operator records, reconciled from dated November 25–26 operator inventory; fresh hardware inventory pending.

| Component | Recorded configuration |
|---|---|
| GPU | PNY NVIDIA GeForce RTX 3060, 12 GB |
| Motherboard | MINISFORUM BD775i SE; SMBIOS board DRFXL rev 1.0 |
| BIOS | 1.15 (2026-01-05), historical October 28 reading; recheck |
| CPU | AMD Ryzen 7 7745HX, 8 cores / 16 threads (operator inventory; reconcile printed board designation) |
| RAM brand / model | Micron MTC16C2085S1SC56BD1 |
| RAM type | DDR5 SO-DIMM |
| RAM module size / count | 2 × 32 GB |
| RAM rated / configured speed | 5600 / 5200 MT/s (reported) |
| Total RAM | 64 GB |
| OS | Debian 13.8; kernel 6.12.113+deb13-amd64 (November 25–26) |
| NVIDIA driver | 590.48.01 (last recorded) |
| CUDA compatibility | 13.1 (last recorded) |
| Case make/model | FOIFKIN F100 (owner-reported; physical confirmation pending) |
| PSU | Pending physical inspection |
| Cooling | Thermalright Aqua Elite 240 ARGB V4 |
| Storage | Crucial P3 Plus CT1000P3PSSD8 1 TB; ORICO 2 TB NVMe; installed, expanded and reboot-validated Dec 5 |

## Rig photos

> Photo placeholder: exterior, interior/cooling, GPU installation. Add original photographs after checking metadata and removing identifying backgrounds, labels and serial numbers.

## Research focus

Speculative decoding, inference throughput and general-purpose agent workload experiments. Historical results require separate evidence review. No CPU upgrade is currently asserted.

## Revision history

- October 28 / November 9: 48 GB mixed DDR5 (16 GB SK hynix + 32 GB Micron), configured 5200 MT/s; superseded by November 25–26 record of 64 GB (2 × 32 GB Micron).
- November 25–26: AMPERE3060-BASE-20261204 profile hardware recorded; software versions are last-known, not Dec 5 live readings.
- December 5: 2 TB clone installed and expanded, 8 GiB swapfile; reboot qualification passed. Preserve previous fixed revision.

See [current revision](revisions/AMPERE3060-2TB-20261205.md) and [throughput report](../../../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md).

See [revision record](revisions/AMPERE3060-BASE-20261204.md).

## December 19 inference qualification

The native Qwen4-35B-A3B Compact / Strata CUDA13 context ladder passed bounded 16K, 32K and 64K tests; 8K failed strict JSON formatting. At 64K allocation, a 58,095-token performance input generated 256 tokens at 56.9 tok/s, with 526 MiB minimum sampled free VRAM. This is experimental evidence, not a new hardware revision or production qualification. See the [December 19 report](../../../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-19-strata/README.md).
