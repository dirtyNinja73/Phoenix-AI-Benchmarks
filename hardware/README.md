# Hardware profiles

Organize by vendor and GPU platform, with separate configuration identifiers for CPU, RAM, cooling and runtime changes. Publish only technical specifications; no serial numbers, MAC addresses, machine IDs or real network names.

## Fleet profiles

- [Tesla P40 (Joel)](nvidia/tesla-p40/README.md) — deployed baseline.
- [RTX 3060 12 GB](nvidia/rtx-3060-12gb/README.md) — deployed baseline.
- [RTX 3070 8 GB](nvidia/rtx-3070-8gb/README.md) — 5900XT installed; GPU cooling qualification pending.
- [Tesla V100 SXM2](nvidia/tesla-v100-sxm2/README.md) — mechanical assembly and initial cooling evidenced; electrical qualification pending.

Unknown hardware details remain pending live confirmation; use profile IDs instead of real hostnames.

- [AMD BC-250](amd/bc-250/README.md) — one historical Bazzite deployment, two planned inference workers.

Each deployed NVIDIA rig has a fixed baseline revision linked from its profile. New hardware changes receive new revision IDs; historical results link to the original revision, not the mutable profile.

- [GTX 1660 SUPER 6 GiB](nvidia/gtx-1660-super/README.md): temporary pre-V100 accelerator; x8 and x16 dated profiles, short inference qualification.
