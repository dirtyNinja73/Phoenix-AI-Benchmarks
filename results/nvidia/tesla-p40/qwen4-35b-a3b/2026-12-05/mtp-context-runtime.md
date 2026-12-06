# BENCH-005K-A — duplicate matrix runtime evidence
Dec 5 2026. Strata 0.2.28 Compact 8K-to-128K scaling, Q4 PLE, P40. Two sequential matrix runs at 16K,32K,64K,128K (off/on each, 3 measured requests each). First matrix complete exit 0 and baseline restored. Second all 24 measured requests recorded, final 128K cleanup still active at snapshot; baseline temporarily down; do not claim restoration yet. All 16 phases reported health.max_context equal requested and verified runtime drafting; short requests only, not full-length prompt qualification.
| Context | Run1 off | Run1 on | Run2 off | Run2 on |
|---|---:|---:|---:|---:|
| 16384 | 41.850 | 53.709 | 41.888 | 53.727 |
| 32768 | 41.878 | 52.819 | 41.836 | 52.759 |
| 65536 | 41.814 | 53.793 | 41.739 | 52.767 |
| 131072 | 41.836 | 54.201 | 41.763 | 54.232 |
Wall tok/s. All on phases 903/1149 accepted/proposed (78.59%); off counters zero. Run1 complete; Run2 16/32/64K exit 0; 128K summary complete, exit code not yet present. 128K engine evidence shows --max-ctx 131072 --kv int8 --mtp sidecar --spec 2. First failed invocation before script existed was not a measurement. Preserve run sets and verify final cleanup before next experiment. Full context ingestion, retrieval, and loaded-context decode remain unqualified.