#!/usr/bin/env python3
"""Parse all 116 FarBoo Studio V2 agent Markdown files, build registry.json, and run strict validations."""
from __future__ import annotations
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "agents"
BRIDGES_DIR = ROOT / "bridges"
REGISTRY_PATH = ROOT / "registry.json"

EXPECTED_DIV_LEADS = {
    "D1": "FB-14",
    "D2": "FB-23",
    "D3": "FB-27",
    "D4": "FB-37",
    "D5": "FB-51",
    "D6": "FB-66",
    "D7": "FB-78",
    "D8": "FB-80",
    "D9": "FB-97",
}
EXPECTED_MEMORY_COUNCIL = {"FB-82", "FB-83", "FB-84", "FB-68", "FB-109"}
EXPECTED_BRIDGES = {f"B{i}" for i in range(1, 9)}


def parse_frontmatter(text: str, path: pathlib.Path) -> dict:
    if not text.startswith("---\n"):
        raise ValueError(f"Missing YAML frontmatter in {path}")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"Unterminated YAML frontmatter in {path}")
    raw = text[4:end].splitlines()
    data: dict = {}
    for line in raw:
        line = line.strip()
        if not line or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            data[k] = [item.strip().strip('"') for item in inner.split(",") if item.strip()]
        elif v.lower() in ("true", "false"):
            data[k] = v.lower() == "true"
        elif (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
            data[k] = v[1:-1]
        else:
            data[k] = v
    return data


def validate_bridges() -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    bridges: list[dict] = []
    found_ids: set[str] = set()
    for p in sorted(BRIDGES_DIR.glob("B*.md")):
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text, p)
        bid = fm.get("id", "")
        found_ids.add(bid)
        for field in ("Goal:", "Output Artifact:", "Authorized Tools / Sources:", "Stop Boundary:"):
            if field not in text:
                errors.append(f"Bridge {bid} ({p.name}) missing 4-field contract item: {field}")
        bridges.append({
            "id": bid,
            "title": fm.get("title", ""),
            "scope": fm.get("scope", ""),
            "participants": fm.get("participants", ""),
            "max_fix_rounds": int(fm.get("max_fix_rounds", 2)),
            "file": str(p.relative_to(ROOT)),
        })
    if found_ids != EXPECTED_BRIDGES:
        errors.append(f"Bridge mismatch: expected {sorted(EXPECTED_BRIDGES)}, got {sorted(found_ids)}")
    return bridges, errors


def main() -> int:
    errors: list[str] = []
    agents: dict[str, dict] = {}
    agent_files = sorted(AGENTS_DIR.rglob("FB-*.md"))

    for p in agent_files:
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text, p)
        aid = fm.get("id", "")
        if not re.fullmatch(r"FB-\d+", aid):
            errors.append(f"Invalid agent ID format: {aid} in {p}")
            continue
        if aid in agents:
            errors.append(f"Duplicate agent ID: {aid}")
            continue
        if fm.get("team", "").startswith("Team 6 ") or fm.get("team", "") == "Team 6":
            errors.append(f"Forbidden Team 6 reference found in {aid}")
        fm["file"] = str(p.relative_to(ROOT))
        agents[aid] = fm

    # 1. Exact count = 116
    if len(agents) != 116:
        errors.append(f"Expected exactly 116 agents, got {len(agents)}")

    # Check consecutive FB-01 .. FB-116
    expected_ids = {f"FB-{i:02d}" if i < 100 else f"FB-{i}" for i in range(1, 117)}
    missing_ids = sorted(expected_ids - set(agents.keys()))
    extra_ids = sorted(set(agents.keys()) - expected_ids)
    if missing_ids:
        errors.append(f"Missing agent IDs: {missing_ids}")
    if extra_ids:
        errors.append(f"Unexpected agent IDs: {extra_ids}")

    # 2. Orphan reports_to refs & 3. Cycle detection
    for aid, info in agents.items():
        parent = info.get("reports_to", "")
        if parent == "TALEB":
            continue
        if parent not in agents:
            errors.append(f"Orphan reports_to: {aid} -> {parent}")

    for aid in agents:
        seen: set[str] = set()
        curr = aid
        while curr != "TALEB" and curr in agents:
            if curr in seen:
                errors.append(f"Cycle detected in reports_to chain involving {aid} -> {curr}")
                break
            seen.add(curr)
            curr = agents[curr].get("reports_to", "")

    # 4. All 9 Division Leads present
    found_leads = {info["division"]: aid for aid, info in agents.items() if info.get("is_division_lead")}
    for div, expected_lead in EXPECTED_DIV_LEADS.items():
        if found_leads.get(div) != expected_lead:
            errors.append(f"Division Lead mismatch for {div}: expected {expected_lead}, got {found_leads.get(div)}")

    # 5. All 5 Memory Council members present
    found_mc = {aid for aid, info in agents.items() if info.get("is_memory_council")}
    if found_mc != EXPECTED_MEMORY_COUNCIL:
        errors.append(f"Memory Council mismatch: expected {sorted(EXPECTED_MEMORY_COUNCIL)}, got {sorted(found_mc)}")

    # 6. All 8 bridges valid & agent bridge refs valid
    bridges, bridge_errors = validate_bridges()
    errors.extend(bridge_errors)
    for aid, info in agents.items():
        for b in info.get("bridges", []):
            if b not in EXPECTED_BRIDGES:
                errors.append(f"Agent {aid} references unknown bridge: {b}")

    # Build team count (numbered teams)
    numbered_teams = sorted({
        re.match(r"Team \d+", info["team"]).group(0)
        for info in agents.values()
        if re.match(r"Team \d+", info.get("team", ""))
    }, key=lambda s: int(s.split()[1]))

    if "Team 6" in numbered_teams:
        errors.append("Team 6 conflict detected in active teams")
    if len(numbered_teams) != 40:
        errors.append(f"Expected 40 active numbered teams, got {len(numbered_teams)}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    registry = {
        "studio": "FarBoo Studio V2",
        "supreme_lead": "FB-79",
        "counts": {
            "specialists": len(agents),
            "divisions": len(found_leads),
            "division_leads": len(found_leads),
            "memory_council": len(found_mc),
            "active_numbered_teams": len(numbered_teams),
            "bridges": len(bridges),
        },
        "excluded": ["Team 6", "standalone 8-role visual design layer"],
        "division_leads": dict(sorted(found_leads.items())),
        "memory_council": sorted(found_mc),
        "active_numbered_teams": numbered_teams,
        "bridges": bridges,
        "agents": dict(sorted(agents.items(), key=lambda kv: int(kv[0].split("-")[1]))),
    }
    REGISTRY_PATH.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("VALIDATION PASSED:")
    print(f"  Specialists:           {registry['counts']['specialists']}")
    print(f"  Active numbered teams: {registry['counts']['active_numbered_teams']} (Team 6 excluded)")
    print(f"  Division Leads:        {registry['counts']['division_leads']}/9")
    print(f"  Memory Council:        {registry['counts']['memory_council']}/5")
    print(f"  Bridges (B1-B8):       {registry['counts']['bridges']}/8")
    print(f"  Orphans / Cycles:      0 / 0")
    print(f"  Registry written to:   {REGISTRY_PATH.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
