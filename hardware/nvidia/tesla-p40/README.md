# Tesla P40 — Pascal: A Second Life

Baseline profile P40-5700X-20261204; operator-reported, prior to planned CPU changes.

| Component | Observed configuration |
|---|---|
| GPU | NVIDIA Tesla P40 nominal 24 GB; 23040 MiB reported usable |
| CPU | AMD Ryzen 7 5700X, 8 cores / 16 threads |
| Motherboard | ASUS TUF GAMING B550-PLUS WIFI II |
| RAM | 64 GB installed class; 62 GiB reported |
| Secondary GPU | Quadro K620, excluded from model inference |
| OS | Debian 13, kernel 6.12.118+deb13-amd64 |
| Driver | 580.178.04; nvidia-smi reported CUDA compatibility 13.0 |
| Runtime | Containerized llama.cpp, pinned CUDA-capable image |
| Cooling | Custom cooling; no standardized cooler comparison |

See [test report](../../../results/nvidia/tesla-p40/qwen4-35b-a3b/2026-12-04/README.md). Hardware identifiers, network configuration and unrelated services deliberately omitted. The reported CUDA compatibility version is not proof of the container toolkit version.
