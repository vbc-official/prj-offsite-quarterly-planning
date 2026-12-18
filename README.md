# Designing Productive Team Offsites and Quarterly Planning Workshops (Thiết kế Team Offsite và Workshop lập kế hoạch quý hiệu quả cao)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-offsite-quarterly-planning` | **License:** MIT

- **EN:** Designs high-ROI team offsites and quarterly planning workshops with clear decision objectives, pre-read packets, balanced working sessions, and post-event action tracking.
- **VI:** **Thiết kế Team Offsite và Workshop lập kế hoạch quý hiệu quả cao** - Tổ chức các buổi offsite và lập kế hoạch quý mang lại ROI cao với mục tiêu quyết định rõ ràng, tài liệu đọc trước, phiên làm việc cân bằng và theo dõi hành động sau sự kiện.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing Productive Team Offsites and Quarterly Planning Workshops** (**Thiết kế Team Offsite và Workshop lập kế hoạch quý hiệu quả cao**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Planning a 1-3 day quarterly planning workshop, annual strategy offsite, or distributed team summit.
- Preventing offsites from turning into exhausting slide marathons with zero concrete decisions.
- Aligning cross-functional leads on next-quarter priorities, trade-offs, and team norms.

**Sample Prompts (EN / VI):**
- *"Use `prj-offsite-quarterly-planning` to execute Designing Productive Team Offsites and Quarterly Planning Workshops for my current project."*
- *"Áp dụng skill `prj-offsite-quarterly-planning` (Thiết kế Team Offsite và Workshop lập kế hoạch quý hiệu quả cao) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing Productive Team Offsites and Quarterly Planning Workshops."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Never use expensive in-person/workshop time to read slides aloud: push all context to mandatory async pre-reads.
- Design every session around a specific output (a ranked list, a resolved trade-off, an OKR draft, or a team agreement).
- Balance intense divergent/convergent working blocks with deliberate social connection and energy breaks.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Offsite Goals & Decisions** | Top 3-5 concrete decisions or artifacts the team must leave with. |
| **Participant List & Logistics** | Headcount, roles, duration (e.g., 1.5 days), and in-person/hybrid format. |
| **Pre-Work Inputs** | Prior-quarter metrics, customer insights, and proposed roadmap candidates. |
| **Budget & Energy Constraints** | Venue, meals, travel fatigue, and accessibility needs. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Offsite Goals & Decisions": "<Top 3-5 concrete decisions or artifacts the team>",
  "Participant List & Logistics": "<Headcount, roles, duration (e.g., 1.5 days), and>",
  "Pre-Work Inputs": "<Prior-quarter metrics, customer insights, and pr>",
  "Budget & Energy Constraints": "<Venue, meals, travel fatigue, and accessibility >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Lock Desired Outcomes and Decision List
  - Write 3-5 explicit exit outcomes (e.g., 'Lock Q3 Top 3 Priorities', 'Resolve Engineering-Support Escalation SLA').
  - Reject any agenda proposal that lacks a clear workshop output.

### Step 2: Distribute Mandatory Pre-Reads 72 Hours Prior
  - Compile a single pre-read packet (15-20 min read max) covering Q-1 results, market/customer data, and open strategic questions.
  - Collect async pre-work votes or top-3 concerns before Day 1 starts.

### Step 3: Sequence the Agenda Around Energy and Modes
  - Schedule high-cognition strategic debates in the morning; use afternoons for interactive breakouts, roadmapping, and team building.
  - Keep blocks to 60-90 minutes with 15-minute breaks and zero 'slide-reading' blocks.

### Step 4: Facilitate Interactive Sessions with Clear Rules
  - Use structured formats (silent brainstorming, dot-voting, 4-quadrant trade-offs, pre-mortems) so introverts and remote participants contribute equally.
  - Park off-topic tangents in a visible Parking Lot and assign an owner to follow up.

### Step 5: Synthesize Decisions and 48-Hour Follow-Through
  - Close the offsite with a 30-minute Commit & Own review: every decision gets an Owner and a Due Date.
  - Publish the Offsite Summary & Action Log within 48 hours and review progress at the next weekly check-in.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Pre-Read Rule: zero status presentations >10 minutes during the offsite; all background reading happens async >= 72h prior.
- Session Output Rule: every 60-90 min block must specify Method (e.g., Silent Write + Dot Vote) and Output Artifact.
- 48-Hour Follow-Up Rule: offsite momentum decays rapidly if decisions and owners are not published within 2 business days.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Packing 10 hours of back-to-back lectures into each day, leaving zero room for real debate or relationship building.
- [!] Running a hybrid offsite without a dedicated remote facilitator, leaving remote attendees as silent observers.
- [!] Leaving the room with great whiteboard photos that never get transcribed into owners and deadlines.

### Verification Checklist
- [ ] Offsite Charter with 3-5 explicit decision/output goals.
- [ ] Pre-Read Packet & Pre-Work Survey (sent >= 72h ahead).
- [ ] Time-boxed Facilitated Agenda with session methods, breaks, and social blocks.
- [ ] Post-Offsite Decision & Action Log published within 48 hours.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-offsite-quarterly-planning.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-offsite-quarterly-planning` (Windows) or `~/.gemini/config/plugins/prj-offsite-quarterly-planning` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-offsite-quarterly-planning/` into `.agents/skills/prj-offsite-quarterly-planning` or `.claude/skills/prj-offsite-quarterly-planning`.

### Repository Layout / Cấu trúc tệp
```text
prj-offsite-quarterly-planning/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-offsite-quarterly-planning/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
