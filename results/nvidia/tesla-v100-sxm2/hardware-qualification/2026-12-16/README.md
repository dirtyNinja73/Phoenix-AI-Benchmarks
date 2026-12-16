# VOLTA-001 — SXM2 workstation conversion

December 16, 2026. **Mechanical assembly and initial cooling operation evidenced; electrical qualification HOLD.** This is a progress report, not a validated installation guide or V100 inference result. V100 disconnected at last confirmed diagnostic.

## Platform

| Component | Configuration |
|---|---|
| Workstation | Dell Precision 5820, board DP/N 002KVM, 950 W PSU |
| CPU / RAM | Xeon W-2225, 512 GiB ECC DDR4 installed, 503 GiB OS-visible in prior benchmark |
| GPU | Tesla V100 SXM2 16 GB HBM2, PG503 |
| Carrier | TNS-SXM2-2P54S, PCB marking JBS-SXM2-2P54-V11 |
| Host adapter | RTE162P54B-2UR |
| Interconnect | Two supplied 50 cm SFF-8654 cross cables (seller specification) |
| Cooling | Machined aluminum conversion spreader, Thermalright Aqua Elite 240 ARGB |
| Thermal interface | OwlTree 6 W/mK pads; Arctic MX-6 planned |
| Firmware display | Quadro K420, POST-only role intended |
| Runtime | Debian 13, kernel 6.12.121+deb13-amd64, proprietary NVIDIA 550.163.01; historical CUDA 12.4 builds; container toolkit now 1.20.3 |

## Mechanical orientation

Operator confirmed that offset fixed locating posts at the middle of the module ends prevent reversed placement. BIOS-sticker end mates with populated U14 socket; regulatory-label end faces power inputs. Second module connector unused; electrical A/B or J1/J2 designation not independently established.

```mermaid
flowchart TD
 P["Carrier power-input end"] --> R["GPU regulatory-label end / unused connector"]
 R --> G["GV100 + HBM2 / heat spreader"]
 G --> B["GPU BIOS-sticker end / populated U14"]
 B --> S["Carrier SlimSAS port end"]
```

## Carrier layout and data path

```text
       [GPU 8-pin] [GPU 8-pin] [DC-IN1 ?]
     +----------------------------------+
     | Regulatory end / no socket      |
     |                                  | FAN3
     |          GPU footprint           | SW1
     |                                  | FAN5
     | U14 socket / BIOS sticker end    |
     +----------------------------------+
         [Port 2] [Port 1]  [MT/AT] [OFF/ON]
```

```mermaid
flowchart LR
 H["Workstation SLOT2 / Gen3 x16 target"] --> A["RTE162P54B-2UR"]
 A -->|Numbered port 1 to 1| C["TNS-SXM2-2P54S"]
 A -->|Numbered port 2 to 2| C
 C --> V["Tesla V100 SXM2"]
```

Seller advertises Gen3 x16 with both cables, x8 with port 1 alone, no NVLink. Match printed port numbers, not physical order. Actual link untested.

## Cooling stack

```mermaid
flowchart TD
 A["240 mm AIO cold plate"] --> B["Thin nonconductive paste at flat interface"]
 B --> C["Machined aluminum heat spreader"]
 C --> D["GV100 die / HBM2 contact surfaces"]
 C --> E["Gap-filling pads on inductors and probable VRM power stages"]
 F["Verified independent cooling supply (proposed)"] --> A
 F --> G["Radiator fans / auxiliary airflow"]
```

Operator confirmed die contact, cooler mounted, pump and both radiator fans operating. Supplied gray pad and replacement blue pad reported equal thickness; actual thickness/compression unknown. HBM2 contact, uniform pressure, final wiring, RPM and sustained cooling unqualified. SATA-powered JEYI hub and UENORTH manual controller are candidates, not qualified pump supplies. Carrier FAN3/FAN5 advertised as temperature-controlled; ratings unknown.

## Proposed power topology — not electrical clearance

```mermaid
flowchart TD
 P["950 W PSU / distribution board"] --> H1["Independent rated OEM GPU harness 1"]
 P --> H2["Independent rated OEM GPU harness 2"]
 H1 --> C["Carrier GPU 8-pin input 1"]
 H2 --> D["Carrier GPU 8-pin input 2"]
 C --> V["SXM2 carrier / V100"]
 D --> V
 P --> F["Verified independent cooling supply"]
 F --> A["AIO pump + radiator fans"]
 U["DC-IN1: leave disconnected in proposed topology"] -.-> V
```

OEM Dell G3W07 cable identification and previous functional GPU cable testing established. Independent routing, sustained current capacity, carrier overhead and transients remain open. Dell system-level graphics budget does not establish 25 A continuous per harness. No EPS cables or improvised splitters. Third-party installation documentation requires both GPU 8-pin inputs and does not prescribe DC-IN1 for standard installation. Exact auxiliary pinout, internal rails and signaling unverified. AT is a proposed standalone setting; documentation describes AT/MT and ON/OFF in companion CRPS board context. SW1 described as ARGB control; combinations unknown. Do not bridge switch pins or energize before clearance. Conceptual diagrams, not electrical schematics.

## Host preflight and failure lessons

- Spare card initially mistaken for K620 enumerated as Quadro K420 (GK107GL, PCI ID 10de:0ff3). NVIDIA 550.163.01 explicitly rejected Kepler; moving slots did not resolve compatibility. POST-only role intended; V100 coexistence untested.
- Debian DKMS module is nvidia-current; generic blacklist attempts did not resolve probe spam. No permanent GRUB change or driver downgrade reported.
- NIC relocation changed predictable interface name; persistent configuration corrected and management access restored.
- Package checks returned no reported errors; Docker active. Container toolkit and related libraries updated 1.20.2 to 1.20.3; driver and kernel preserved. Failed nvidia-persistenced and systemd-modules-load units remain under investigation.
- Above 4G MMIO enabled per operator. Intended allocation: SLOT1 single dual-port 10GbE NIC, SLOT2 V100 adapter, SLOT4 K420. Final placement and negotiation pending.

## Qualification gates

| Gate | Status |
|---|---|
| Hardware / mechanical orientation | Operator confirmed |
| GPU mounting, die contact, cooler installed | Operator confirmed |
| Initial pump and radiator fan operation | Operator confirmed |
| PSU and OEM harness identification | Documented |
| Above 4G MMIO | Operator confirmed |
| Harness rating/routing, standalone sequencing | OPEN |
| Final cooling wiring, HBM2 contact and RPM | OPEN |
| Failed-service analysis | OPEN |
| V100 POST, enumeration, SM70 execution | NOT TESTED |
| Sustained thermal/load and inference | NOT TESTED |

## Preserved pre-V100 reference

Same workstation previously ran GTX 1660 SUPER with Qwen4-35B-A3B-UD-Q3_K_XL. These are historical GTX results, not V100 results.

| Matched short-prompt engine | Decode tok/s (Gen3 x16) |
|---|---:|
| llama.cpp CPU-MoE | 18.496 |
| Strata adaptive | 33.286 |
| Strata deterministic | 24.964 |

[Throughput report](../../../gtx-1660-super/qwen4-35b-a3b/2026-12-09/README.md), [semantic qualification](../../../gtx-1660-super/qwen4-35b-a3b/2026-12-09-semantic/README.md), [PLE qualification](../../../gtx-1660-super/qwen4-35b-a3b/2026-12-09-ple/README.md). Revised semantic suite 72/72 across 12 distinct fixtures; mmap selected experimental PLE baseline. Preserve original workload pins and account for toolkit/accelerator changes. No new leaderboard entry.

## References and limits

- [Carrier installation reference](https://manuals.plus/ae/1005012040053388) (third-party)
- [Dell G3W07](https://www.dell.com/en-us/shop/dell-vga-power-cable/apd/cpx-g3w07/wifi-and-networking)
- [Dell power specifications](https://www.dell.com/support/manuals/en-us/precision-5820-workstation/precision_5820_om_pub/power-specifications?guid=guid-b8e9f4c0-5d89-4b94-90ed-72074227aa92&lang=en-us)
- [SXM2 reverse engineering](https://bbenchoff.com/pages/SXM2PCIe.html) (different carrier, not proof of exact circuitry)

Original diagrams reconstructed from operator observations and prior seller documentation. References carried forward, not independently revalidated in this publication. Summary-only evidence; no raw logs, photos, serial numbers, private host identifiers, network topology or model weights published. No independent reproduction or production qualification.

**Old Silicon. New Purpose. Evidence before announcement.**

## December 16 follow-up: cooling checklist

Operator marked all seven final cooling preflight checklist items complete: thermal paste at the spreader/cold-plate interface, HBM2 contact, even mounting pressure, correctly rated continuous 12 V pump supply and full-speed operation, both radiator fans operating with final wiring, VRM airflow and electrical isolation. This is operator self-attestation, not measured RPM, contact-pressure, controller-rating or thermal-load evidence; exact final supply/controller topology has not been separately provided. Sustained cooling, temperature telemetry and electrical power-on clearance remain pending. AT + ON is proposed, not confirmed standalone behavior or permission to energize.
