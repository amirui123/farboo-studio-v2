#!/usr/bin/env python3
"""FarBoo Studio V2 CLI Orchestrator (pure Python 3 stdlib)."""
from __future__ import annotations
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "registry.json"

TIER_CONFIG = {
    "S": {
        "budget": "4–8 specialists",
        "divisions": ["D8", "D4"],
        "bridges": ["B8"],
        "memory_checkpoint": "FB-82 write-back (ADR/lesson if durable)",
    },
    "M": {
        "budget": "12–24 specialists",
        "divisions": ["D8", "D2", "D4"],
        "bridges": ["B1", "B3", "B8"],
        "memory_checkpoint": "FB-84 brief lock + FB-83 delta snapshot",
    },
    "L": {
        "budget": "35–60 specialists",
        "divisions": ["D1", "D2", "D3", "D4", "D6", "D7", "D8", "D9"],
        "bridges": ["B1", "B2", "B3", "B4", "B6", "B8"],
        "memory_checkpoint": "Full Memory Council wave checkpoints (FB-82, FB-83, FB-84, FB-68, FB-109)",
    },
    "XL": {
        "budget": "Dynamic phased full roster (never 116 writing at once)",
        "divisions": ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9"],
        "bridges": ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8"],
        "memory_checkpoint": "Mandatory wave-boundary snapshot after every wave + full 4-Stamp & D9 gate",
    },
}


def load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        print("Error: registry.json missing. Run `python3 scripts/sync_and_validate.py` first.", file=sys.stderr)
        raise SystemExit(1)
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def cmd_status(_args: argparse.Namespace) -> int:
    reg = load_registry()
    c = reg["counts"]
    lead = reg["agents"][reg["supreme_lead"]]
    print(f"Studio:                {reg['studio']}")
    print(f"Health:                OK (validated registry)")
    print(f"Supreme Lead:          {lead['id']} {lead['name']} ({lead['role']})")
    print(f"Specialists:           {c['specialists']}")
    print(f"Active Numbered Teams: {c['active_numbered_teams']} (excluded: {', '.join(reg['excluded'])})")
    print(f"Division Leads:        {c['division_leads']} -> {', '.join(f'{k}:{v}' for k, v in reg['division_leads'].items())}")
    print(f"Memory Council:        {c['memory_council']} -> {', '.join(reg['memory_council'])}")
    print(f"Bridges:               {c['bridges']} (B1–B8)")
    print("Circuit Breaker:       max 2 fix rounds per defect")
    return 0


def cmd_triage(args: argparse.Namespace) -> int:
    reg = load_registry()
    tier = args.tier.upper()
    cfg = TIER_CONFIG[tier]
    task = args.task.strip()
    lower = task.lower()

    divisions = list(cfg["divisions"])
    bridges = list(cfg["bridges"])
    if tier in ("S", "M"):
        if any(k in lower for k in ("audio", "sound", "music", "voice", "lufs")):
            if "D5" not in divisions:
                divisions.append("D5")
            if "B5" not in bridges:
                bridges.append("B5")
        if any(k in lower for k in ("mobile", "ios", "android", "swift", "kotlin", "rtl")):
            if "D3" not in divisions:
                divisions.append("D3")
            if "B3" not in bridges:
                bridges.append("B3")
        if any(k in lower for k in ("content", "copy", "article", "video", "quote")):
            if "D1" not in divisions:
                divisions.append("D1")
            if "B1" not in bridges:
                bridges.append("B1")

    divisions = sorted(set(divisions), key=lambda d: int(d[1:]))
    bridges = sorted(set(bridges), key=lambda b: int(b[1:]))
    active_leads = [
        f"{d}: {reg['division_leads'][d]} {reg['agents'][reg['division_leads'][d]]['name']}"
        for d in divisions
    ]

    print(f"=== FarBoo Studio V2 Triage ===")
    print(f"Task:               {task}")
    print(f"Tier:               {tier} ({cfg['budget']})")
    print(f"Supreme Lead:       FB-79 Rastin")
    print(f"Active Divisions:   {', '.join(divisions)}")
    print(f"Activated Leads:    {'; '.join(active_leads)}")
    print(f"Bridges Active:     {', '.join(bridges)}")
    print(f"Memory Checkpoint:  {cfg['memory_checkpoint']}")
    print("Circuit Breaker:    Max 2 fix rounds per defect -> stop & escalate to FB-79 Rastin")
    print("Final Gate:         FB-39 (Security) | FB-45 (14-pt QA) | FB-66 (WCAG/Ethics) | FB-78+FB-92 (SOTY) | D9 Pair")
    return 0


def cmd_agent(args: argparse.Namespace) -> int:
    reg = load_registry()
    aid = args.agent_id.upper()
    if aid not in reg["agents"]:
        print(f"Error: agent {aid} not found in registry.", file=sys.stderr)
        return 1
    info = reg["agents"][aid]
    spec_path = ROOT / info["file"]
    print(spec_path.read_text(encoding="utf-8").strip())
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="FarBoo Studio V2 Orchestrator CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="Show live studio counts & health")
    p_status.set_defaults(func=cmd_status)

    p_triage = sub.add_parser("triage", help="Triage a task into Tier S/M/L/XL routing")
    p_triage.add_argument("--tier", required=True, choices=["S", "M", "L", "XL", "s", "m", "l", "xl"])
    p_triage.add_argument("--task", required=True, help="Task description")
    p_triage.set_defaults(func=cmd_triage)

    p_agent = sub.add_parser("agent", help="Print specialist spec & collaborators")
    p_agent.add_argument("agent_id", help="Specialist ID, e.g. FB-79")
    p_agent.set_defaults(func=cmd_agent)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
