# 6-Wave Execution Lifecycle

1. **Wave 0 · Intake & Memory Read:** `FB-79` + `FB-84` read prior snapshot, assign Tier `S/M/L/XL`, write *Project Brief Lock*.
2. **Wave 1 · Discovery & Spec Lock:** `D1` + `D7` + active `D9` pairs lock verified facts, live references, and 2026 baselines.
3. **Wave 2 · Parallel Craft Waves:** Independent research/review lanes run in parallel; **file writes remain single-threaded** per artifact.
4. **Wave 3 · Integration & Bridge Sync (`B1–B8`):** `FB-80` merges outputs and verifies every 4-field bridge contract artifact.
5. **Wave 4 · Harsh Multi-Gate QA & Security Sign-Off:** Clean-context 4-Stamp Gate (`FB-39`, `FB-45`, `FB-66`, `FB-78+FB-92`) + active `D9` pair.
6. **Wave 5 · Delivery & Memory Write-Back:** `FB-79` reports concisely in Persian ending with `⟐`; `FB-82` records ADR/Post-Mortem and `FB-83` saves delta snapshot.

**Circuit Breaker:** Max 2 fix loops per defect inside a wave before stopping and escalating to the Division Lead and `FB-79`.
