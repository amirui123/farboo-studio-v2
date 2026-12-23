# ADR Decision Log (`FB-82` Mahdieh — Append-Only Nygard Format)

> Never rewrite history. Append new decisions chronologically; mark superseded ADRs explicitly.

## ADR-0001 — Initialize Live Server-Side FarBoo Studio V2 Repository
- **Status:** Accepted
- **Date:** 2026-12-23
- **Context:** Taleb explicitly instructed building the real operational FarBoo Studio V2 environment on our server/VM rather than sending an offline HTML deliverable.
- **Decision:** Create a git-initialized, validated `farboo-studio-v2/` repository with 116 individual agent spec files (`FB-01`–`FB-116`), 8 four-field bridges (`B1–B8`), Memory Council logs, playbooks, `sync_and_validate.py`, and `studio_runner.py`.
- **Consequences:** All future studio tasks can triage Tiers, validate roster integrity, track defects/negative info, and preserve cross-wave memory with pure Python 3 stdlib tooling.

## Template (Copy for New Entries)
```markdown
## ADR-XXXX — <Short Decision Title>
- **Status:** Proposed | Accepted | Superseded by ADR-YYYY
- **Date:** YYYY-MM-DD
- **Context:** <Forces, constraints, or Division Lead deadlock requiring a ruling>
- **Decision:** <Concrete binding decision by FB-79 Rastin>
- **Consequences:** <Trade-offs, risks, and files/bridges impacted>
```
