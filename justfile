default:
    @just --list

audit: audit-leaks audit-workflows

check: lint audit

refresh: check

audit-leaks:
    betterleaks git . --no-banner --redact

audit-workflows:
    zizmor .

lint:
    python3 scripts/lint_skills.py
    python3 scripts/lint_mcps.py
    python3 scripts/lint_instructions.py
