#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="443"
SKILL_SLUG="prj-offsite-quarterly-planning"
REPO_URL="https://github.com/vbc-official/prj-offsite-quarterly-planning.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Offsite Goals & Decisions" "Top 3-5 concrete decisions or artifacts the team must leave with."
  printf '  - %s: %s\n' "Participant List & Logistics" "Headcount, roles, duration (e.g., 1.5 days), and in-person/hybrid format."
  printf '  - %s: %s\n' "Pre-Work Inputs" "Prior-quarter metrics, customer insights, and proposed roadmap candidates."
  printf '  - %s: %s\n' "Budget & Energy Constraints" "Venue, meals, travel fatigue, and accessibility needs."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Offsite Charter with 3-5 explicit decision/output goals."
  printf '%s\n' "2. [ ] Pre-Read Packet & Pre-Work Survey (sent >= 72h ahead)."
  printf '%s\n' "3. [ ] Time-boxed Facilitated Agenda with session methods, breaks, and social blocks."
  printf '%s\n' "4. [ ] Post-Offsite Decision & Action Log published within 48 hours."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
