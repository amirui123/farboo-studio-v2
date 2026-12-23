# FarBoo Studio V2 — Management Playbook

Distilled Dec 23, 2026 from primary AI multi-agent and engineering-management research.

## 1. Anti-Swarm Rule (Brooks' Law & Token Tax)
- **Brooks' Law:** `n(n-1)/2` peer channels explode quadratically (116 peers = 6,670 channels; 10 peers = 45). Never let specialists chatter freely — route strictly through Tier caps, Division Leads, and `B1–B8`.
- **Token Tax (Anthropic):** Single agents burn ~4× chat tokens; multi-agent burns ~15×. Spawn multi-agent only for breadth-first parallelism, context beyond one window, or independent review.
- **Single-Threaded Writes (Cognition 2025/2026):** Parallelize *intelligence* (research, ideation, QA), keep *writes* single-threaded per file/artifact.

## 2. The 4-Field Delegation Contract (MAST `arXiv:2503.13657`)
Sharper role/spec definitions alone lifted success **+9.4%** with the same model. Every handoff requires:
1. **Goal:** One concrete, testable outcome.
2. **Output Artifact:** Exact file path, schema, or brief structure.
3. **Authorized Tools / Sources:** Where to look (and where NOT to look).
4. **Stop Boundary:** Explicit non-goals, max calls/loops, and exit condition.

## 3. Artifact-First Communication & Team Topologies
- Write full specs, code, and audits to disk/memory; pass lightweight pointers through `FB-79` Rastin.
- Align `B1–B8` bridges with real product seams (Conway's Law).
- Map squads cleanly: *Stream-Aligned* (end-to-end delivery), *Enabling* (temporary coaching), *Complicated-Subsystem* (shaders/security/DB), *Platform* (shared design tokens).

## 4. Leadership Cadence (Andy Grove TRM & Paired Indicators)
- **Manager Pattern (OpenAI):** `FB-79` orchestrates Division Leads for unified synthesis.
- **Handoff Pattern:** One-way control transfer only for clean sequential phases (Spec Lock → Single-Thread Writer → Harsh Jury).
- **Task-Relevant Maturity (TRM):** Low TRM → prescriptive steps; Medium TRM → coach goals/constraints; High TRM → outcome & standards, hands-off.
- **Paired Indicators:** Always balance speed with an independent counterweight (e.g., build speed ↔ escaped defects/rework; visual polish ↔ RTL/mobile layout breakage).

## 5. Shape Up Circuit Breaker (Max 2 Rounds)
- Fixed wave appetite. **Max 2 fix loops** per defect.
- If still failing after Loop 2: STOP automatically, log in `memory/defect-ledger.json`, escalate to `FB-79` Rastin (or Taleb for taste/scope rulings).

## Primary Sources
- MAST (UC Berkeley, 2025): https://arxiv.org/abs/2503.13657
- Anthropic — Building Effective Agents / Multi-Agent Research: https://www.anthropic.com/research/building-effective-agents
- OpenAI — Practical Guide to Building Agents: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
- Cognition — Don't Build Multi-Agents / What's Actually Working: https://cognition.com/blog/dont-build-multi-agents
- Shape Up — Circuit Breaker: https://basecamp.com/shapeup/4.5-appendix-06
- Brooks' Law & Conway's Law: https://en.wikipedia.org/wiki/Brooks%27s_law | https://martinfowler.com/bliki/ConwaysLaw.html
