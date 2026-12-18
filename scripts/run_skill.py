#!/usr/bin/env python3
"""Python runner and input validator for prj-offsite-quarterly-planning."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "443",
  "slug": "prj-offsite-quarterly-planning",
  "title": "Designing Productive Team Offsites and Quarterly Planning Workshops",
  "description": "Designs high-ROI team offsites and quarterly planning workshops with clear decision objectives, pre-read packets, balanced working sessions, and post-event action tracking.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Offsite Goals & Decisions",
      "detail": "Top 3-5 concrete decisions or artifacts the team must leave with."
    },
    {
      "field": "Participant List & Logistics",
      "detail": "Headcount, roles, duration (e.g., 1.5 days), and in-person/hybrid format."
    },
    {
      "field": "Pre-Work Inputs",
      "detail": "Prior-quarter metrics, customer insights, and proposed roadmap candidates."
    },
    {
      "field": "Budget & Energy Constraints",
      "detail": "Venue, meals, travel fatigue, and accessibility needs."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lock Desired Outcomes and Decision List",
      "actions": [
        "Write 3-5 explicit exit outcomes (e.g., 'Lock Q3 Top 3 Priorities', 'Resolve Engineering-Support Escalation SLA').",
        "Reject any agenda proposal that lacks a clear workshop output."
      ]
    },
    {
      "stepTitle": "Distribute Mandatory Pre-Reads 72 Hours Prior",
      "actions": [
        "Compile a single pre-read packet (15-20 min read max) covering Q-1 results, market/customer data, and open strategic questions.",
        "Collect async pre-work votes or top-3 concerns before Day 1 starts."
      ]
    },
    {
      "stepTitle": "Sequence the Agenda Around Energy and Modes",
      "actions": [
        "Schedule high-cognition strategic debates in the morning; use afternoons for interactive breakouts, roadmapping, and team building.",
        "Keep blocks to 60-90 minutes with 15-minute breaks and zero 'slide-reading' blocks."
      ]
    },
    {
      "stepTitle": "Facilitate Interactive Sessions with Clear Rules",
      "actions": [
        "Use structured formats (silent brainstorming, dot-voting, 4-quadrant trade-offs, pre-mortems) so introverts and remote participants contribute equally.",
        "Park off-topic tangents in a visible Parking Lot and assign an owner to follow up."
      ]
    },
    {
      "stepTitle": "Synthesize Decisions and 48-Hour Follow-Through",
      "actions": [
        "Close the offsite with a 30-minute Commit & Own review: every decision gets an Owner and a Due Date.",
        "Publish the Offsite Summary & Action Log within 48 hours and review progress at the next weekly check-in."
      ]
    }
  ],
  "rules": [
    "Pre-Read Rule: zero status presentations >10 minutes during the offsite; all background reading happens async >= 72h prior.",
    "Session Output Rule: every 60-90 min block must specify Method (e.g., Silent Write + Dot Vote) and Output Artifact.",
    "48-Hour Follow-Up Rule: offsite momentum decays rapidly if decisions and owners are not published within 2 business days."
  ],
  "pitfalls": [
    "Packing 10 hours of back-to-back lectures into each day, leaving zero room for real debate or relationship building.",
    "Running a hybrid offsite without a dedicated remote facilitator, leaving remote attendees as silent observers.",
    "Leaving the room with great whiteboard photos that never get transcribed into owners and deadlines."
  ],
  "checklist": [
    "Offsite Charter with 3-5 explicit decision/output goals.",
    "Pre-Read Packet & Pre-Work Survey (sent >= 72h ahead).",
    "Time-boxed Facilitated Agenda with session methods, breaks, and social blocks.",
    "Post-Offsite Decision & Action Log published within 48 hours."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
