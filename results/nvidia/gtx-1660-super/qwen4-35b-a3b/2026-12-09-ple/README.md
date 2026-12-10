# PLE storage and memory qualification

Date: 2026-12-09. Status: bounded experimental qualification PASS.

## Platform and method

Dell Precision 5820, Xeon W-2225, 512 GiB ECC DDR4 (503 GiB visible), GTX 1660 SUPER 6 GiB, PCIe Gen3 x16, Debian 13, NVIDIA 550.163.01, CUDA 12.4, Strata adaptive 0.1.78 (locally patched build), Qwen4-35B-A3B-UD-Q3_K_XL. Source commit 3c18849d1ec6a9d737c05a691b0f339f502da6e5.

Compared direct, mmap and RAM PLE modes with the same prepared model, expert profile, auto expert cache (1177 observed slots), FP16 KV, 4096 context, 512 prefill batch, greedy decoding, no speculative drafts, expert-arena THP disabled and no explicit huge pages. Fixed-length runs used 128 generated tokens, EOS stopping disabled; semantic runs enabled EOS. Fresh containers, one warmup and five measured runs per mode per workload, rotating order. Existing warm filesystem cache, no global eviction. Short fixture: 32 input IDs. Diverse fixture: 2048 input IDs, 586 unique IDs, encoded from committed technical source with original model tokenizer. Historical repetitive fixture (37 unique IDs) matched current tokenizer at all 2048 positions; six longer-prompt pilots across both fixtures. No repeated long repetitive benchmark.

## Results

| Input tokens | PLE mode | Decode tok/s | Prefill tok/s | TTFT ms | Wall s | NVMe reads MiB | Locked GiB |
|---|---|---|---|---|---|---|---|
| 32 | direct | 34.124 | 43.980 | 876.90 | 10.616 | 25.427 | 0 |
| 32 | mmap | 34.268 | 42.092 | 920.04 | 10.524 | 0 | 0 |
| 32 | ram | 34.368 | 43.492 | 890.18 | 11.376 | 0 | 10.729 |
| 2048 | direct | 32.736 | 126.662 | 16332.48 | 26.230 | 114.691 | 0 |
| 2048 | mmap | 32.608 | 126.706 | 16332.54 | 26.204 | 0 | 0 |
| 2048 | ram | 32.794 | 126.664 | 16344.16 | 27.026 | 0 | 10.729 |

Means over five measured runs; locked memory is peak observed. Decode CV percentages short: 1.841, 2.202, 2.624; diverse: 0.495, 0.514, 1.182. Engine-reported diverse PLE prefill time: 2.18, 1.40, 1.04 ms respectively (mean shares 0.01349%, 0.00866%, 0.00643%). These counters do not isolate all PLE costs. NVMe counters are host-wide, not process attribution. No statistically established speed advantage. Short mmap TTFT was 4.92% higher than direct; diverse TTFT was effectively unchanged. RAM mode increased diverse wall time 3.03%.

Thirty measured runs, six warmups, six longer-prompt pilots and three initial smoke requests completed; 3840 measured output tokens. Measured peak GPU 65 C, CPU 73 C, VRAM 5214 MiB, minimum available RAM 471.466 GiB across repeated diverse runs. All 691 measured active samples in that experiment at Gen3 x16. Zero swap reported; lock released after runs. No matching kernel errors. Model and engine integrity verified.

## Semantic regression

With mmap as the only inference argument change, all 12 frozen strict-output cases passed and matched direct-mode answers and token sequences exactly (79 generated tokens including EOS). 12 EOS stops, zero post-EOS violations, 2/2 correct strict JSON, zero runtime errors. Observational mean generation 24.7775 tok/s and TTFT 1344.65 ms vs direct 25.3983 and 1332.81; variable short answers are not a controlled throughput benchmark. All three fixed-length modes had five distinct measured output hashes per workload; no universal determinism or correctness claim.

## Decision and limitations

Select mmap as experimental baseline; direct fallback; RAM deferred. Zero observed warm-cache NVMe reads without extra PLE locking; comparable measured throughput. RAM mode lock was demonstrated, but its full semantic suite was not run. Initial benchmark launch blocked by missing GNU time executable (exit 127, container never started); installed Debian time 1.9-0.2, verified timing and package health, preserved failed evidence and reran unchanged harness. No persistent memory policy changes.

Next: verify expert-arena backing with THP and explicit HugeTLB, then extended context/retrieval and accelerator regression. Cold cache, pressure, sustained service and V100 remain unqualified. Not a production deployment. Operator-observed summary evidence only; no raw private logs or weights distributed. See [CSV](summary.csv). Separate workload from historical GPU leaderboard.
