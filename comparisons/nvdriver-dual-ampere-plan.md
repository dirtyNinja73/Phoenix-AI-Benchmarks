# PHX-RSCH-NVDRIVER-001 — Dual Ampere P2P research

Date: 2026-12-09. Status: proposed / blocked pending prerequisites. No experimental driver deployment or measured results claimed.

## Sources and findings
- [nvdriver upstream](https://github.com/nvdriver/nvdriver), [parity and unlocks](https://github.com/nvdriver/nvdriver/blob/master/docs/PARITY_AND_UNLOCKS.md), [video and reported tests](https://www.youtube.com/watch?v=KHobK_SwTUI).
- nvdriver replaces the Linux kernel driver while retaining NVIDIA firmware and userspace; gpu-unlock instead changes Tensor Core initialization before the stock driver loads ([upstream](https://github.com/Zagitta/gpu-unlock), [video](https://www.youtube.com/watch?v=Ac5eV43to4A)). They are separate experiments; do not combine them without explicit compatibility evidence.
- Video reports RTX 3090-to-V100 one-way writes at 3.07 GB/s over Gen3 x4 with zero errors, using a patched CUDA check; this is not proof of bidirectional P2P or application compatibility. Upstream README reviewed Dec 9 reports 11–12% prefill improvement on dual RTX 5060 Ti; not transferable to Ampere without testing.
- Video reports V100 driver-only performance within noise; resident experts vs disk paging yielded ~1.9x decode and ~3x prefill, with ~5% additional memory-overclock gain. These are third-party reports, not Phoenix data.
- Upstream live validation list does not establish exact RTX 3060/3070 pair qualification; [reported RTX 3060 freeze](https://github.com/nvdriver/nvdriver/issues/164) warrants caution. Track Pascal/P40, Turing/1660 SUPER, Ampere and planned V100 support. No purchases based on prospective support.
- Other reported capabilities: ReBAR, CMP compute, NVENC session limits, profiling, GPUDirect RDMA development. Local PCIe P2P is not cross-host RDMA; ordinary 10GbE does not establish GPUDirect support.

## Proposed zero-cool experiment
Dell Precision 5820, Xeon W-2225, 512 GiB ECC, existing GTX 1660 SUPER baseline. Temporarily test RTX 3060 12 GB and RTX 3070 8 GB (20 GB aggregate, not contiguous memory); nominal combined GPU board power ~390 W, actual card limits vary. Do not supersede planned V100 experiment or move active cards without approval. Check exact PSU, native auxiliary connectors, slot spacing, electrical widths, airflow and physical fit first; no adapters of uncertain rating. Capture PCIe topology under load, IOMMU/ACS, Above 4G decoding and BAR sizes. Preserve the qualified boot disk and use a disposable test OS with local console and recovery media; do not assume stock driver 550 or 620 compatibility. Preserve display access. Never disable security controls or install unreviewed kernel code autonomously.

## Qualification sequence
1. RTX 3070 replacement fan installed and both fans qualified; stock thermal and sustained stability pass; capture original-host stock Tensor Core and Qwen4 baselines before relocation. Preserve RTX 3060 baseline.
2. Confirm power/cooling/slot topology and restoration plan; capture current 1660 SUPER baseline and disk backup. Use stock driver first; test each GPU separately then both.
3. Record nvidia-smi -L, nvidia-smi topo -m, lspci -tv, lspci -vv, kernel logs, actual link width/speed, driver and CUDA userspace, model hash and software revision. Run CUDA peer capability and verified bidirectional read/write tests; compare host-staged transfers, latency and bandwidth. Unsupported access is a valid result.
4. Pin an upstream revision, audit compatibility and installer/uninstaller, and test nvdriver on isolated boot media only after human approval. Keep clocks stock and gpu-unlock disabled. Repeat all tests, including data integrity, repeated runs, cold boot and sustained workload. Record any user-space patch as a separate experimental variable.
5. Compare llama.cpp single GPU vs dual GPU layer/row split where supported, identical GGUF, prompt/token IDs, context, KV settings, warmup and >=5 repeats. Measure prefill, decode, TTFT, peak VRAM, RAM/swap, GPU power, temperature, errors, output correctness and determinism. Test 2K/8K/16K/32K actual inputs where feasible. Do not assume P2P improves inference or that 30 GB model fits 20 GB VRAM.
6. Abort on fan failure, thermal threshold (prior 80 C abort gate or stricter vendor limit), GPU errors, corruption, hangs or unstable power. Restore stock boot disk and original GPUs/hosts; verify baseline services and drivers. No autonomous resets or reboots. Publish failures as well as successes.

## Agent lessons
No guessed hardware state; distinguish installation from runtime proof; preserve baseline evidence, pin revisions, require parity/data correctness and human approval for driver changes, resets, reboots and security changes. Documentation is preparation; use is evidence. Research backlog only; no completion slot change.
