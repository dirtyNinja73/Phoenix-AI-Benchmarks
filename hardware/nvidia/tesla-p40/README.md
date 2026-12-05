# Tesla P40 — Pascal: A Second Life

Baseline profile P40-5700X-20261204; operator-reported, prior to planned CPU changes.

| Component | Observed configuration |
|---|---|
| GPU | NVIDIA Tesla P40 nominal 24 GB; 23040 MiB reported usable |
| CPU | AMD Ryzen 7 5700X, 8 cores / 16 threads |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II |
| RAM | 64 GB DDR4 installed class; 62 GiB reported |
| RAM brand / model | Pending confirmation |
| RAM module size / count | Pending confirmation |
| RAM rated / configured speed | Pending confirmation |
| Secondary GPU | Quadro K620, excluded from model inference |
| OS | Debian 13, kernel 6.12.118+deb13-amd64 |
| Driver | 580.178.04; nvidia-smi reported CUDA compatibility 13.0 |
| Runtime | Containerized llama.cpp, pinned CUDA-capable image |
| Cooling | Frozen Notte 360 AIO and auxiliary 40 mm cooling fans, operator-reported |
| Case | Iota C70 BK, operator-reported |
| PSU | KN750 750 W, last recorded |
| GPU board vendor | Pending confirmation |
| Storage | 2 TB NVMe, operator-reported |

See [test report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Hardware identifiers, network configuration and unrelated services deliberately omitted. The reported CUDA compatibility version is not proof of the container toolkit version.

## Rig photos

> Photo placeholder: exterior, interior/cooling, GPU installation. Use original photographs after privacy and metadata review.

## Upcoming upgrade

Ryzen 7 5800X is planned after the RTX 3070 CPU migration succeeds. Retain this 5700X baseline and test matched workloads. No installation or performance gain is asserted.
