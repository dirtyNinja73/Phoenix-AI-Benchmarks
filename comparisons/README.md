# Upgrade research — was it worth it?

## Upcoming experiments

| Platform | Current baseline | Planned change | Question |
|---|---|---|---|
| Tesla P40 | Ryzen 7 5700X | Ryzen 7 5800X | Does CPU-assisted inference, prompt processing or latency improve while GPU and model stay constant? |
| RTX 3070 | Ryzen 7 5800X | Ryzen 9 5900XT installed Dec 6 | Does additional CPU capacity improve preprocessing, concurrent tasks and orchestration? |
| RTX 3060 | Current MINISFORUM platform | ORICO 2 TB clone installed Dec 5; boot validated | Does storage affect load time rather than steady-state decode? |
| Tesla V100 SXM2 | Not deployed | New converted accelerator platform | What is achievable after safety and compatibility qualification? |

The CPU placement is owner-confirmed: the RTX 3070 receives the Ryzen 9 5900XT first, then its released Ryzen 7 5800X moves to the Tesla P40. The RTX 3070 is the stronger candidate for CPU-heavy preprocessing and concurrent orchestration; the P40 may still benefit from its own CPU upgrade. These are testable hypotheses, not measured gains. Complete pending original-CPU long-input testing before the P40 swap and preserve both baseline revisions.

RTX 3060 storage migration is completed; storage-only A/B measurement remains pending. RTX 3070 CPU installation verified; P40 CPU transfer remains pending. RTX 3070 matched inference comparison is blocked on cooling qualification. Preserve pre-change evidence; compare matched runs. GPU-bound decode may show little improvement despite a faster CPU. The answer may differ by workload.

**Was the upgrade worth it? Did it make a difference? We shall find out.**

Use the [hardware change A/B template](../methodology/hardware-change-template.md) and [benchmark run template](../methodology/benchmark-run-template.md).

[Matched-workload RTX 3060 vs P40 throughput report](../results/nvidia/rtx-3060-12gb/qwen4-35b-a3b/2026-12-05/README.md) is not a storage-only A/B.

## Completed PCIe slot experiment — December 9

[GTX 1660 SUPER matched comparison](../results/nvidia/gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md): electrically x8 to x16, deterministic Strata +42.90%, adaptive +3.84%, llama.cpp CPU-MoE +1.10%. Deterministic output unchanged. No additional hardware purchased for the relocation. V100 regression remains planned.
