# FarBoo Studio V2

Operational server-side repository for **FarBoo Studio V2** (116 specialists `FB-01`–`FB-116`, 40 active numbered teams, Team 6 & standalone 8-role visual layer permanently excluded).

## Quick Commands

```bash
# Validate all 116 specs, hierarchy, bridges, and rebuild registry.json
python3 scripts/sync_and_validate.py

# Check live studio health and counts
python3 orchestrator/studio_runner.py status

# Triage a task by complexity tier (S | M | L | XL)
python3 orchestrator/studio_runner.py triage --tier L --task "Build matte-black RTL web app"

# Inspect a specific specialist
python3 orchestrator/studio_runner.py agent FB-79
```

## Directory Map

- `STUDIO.md` — operational charter, leadership, Memory Council, Tier routing, and Taste Book summary
- `agents/d01-content/` .. `agents/d09-languages/` — 116 individual specialist specs (`FB-01.md`–`FB-116.md`)
- `bridges/B1.md` .. `bridges/B8.md` — 4-field Handoff Contract specs (`Goal`, `Output Artifact`, `Authorized Tools/Sources`, `Stop Boundary`)
- `memory/` — `taste-book.md`, `adr-log.md`, `defect-ledger.json`, `negative-info.md`, `wave-snapshots/`
- `playbooks/` — `management-playbook.md`, `tier-routing.md`, `wave-lifecycle.md`
- `rnd/` — `leaders-wave1-wave2-notes.md` (10 upgraded leaders)
- `scripts/sync_and_validate.py` — pure Python 3 stdlib validator & `registry.json` builder
- `orchestrator/studio_runner.py` — pure Python 3 stdlib CLI orchestrator
- `workspaces/active/` — clean workspace slot for future active studio projects
