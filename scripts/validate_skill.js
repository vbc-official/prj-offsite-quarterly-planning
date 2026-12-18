#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
