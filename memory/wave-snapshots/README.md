# Wave Checkpoint Snapshots (`FB-83` Farzam & `FB-84` Parvin)

Store compact delta snapshots at the end of each wave (Wave 0–5) before advancing or ending a session.

- Naming: `YYYY-MM-DD-<project-slug>-w<0-5>.md`
- Required sections:
  1. Active Tier & Activated Divisions
  2. Completed Artifacts (paths + owners)
  3. Open Defects & Loop Count (`max 2`)
  4. Negative Info / Rejected Paths Added
  5. Next Wave Entry Contract (4 fields)
