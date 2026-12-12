# the private monorepo only: the public mirror has no site/
mod? site

default:
    @just --list

audit: audit-leaks

check: lint audit

refresh: check

audit-leaks:
    betterleaks git . --no-banner --redact

lint:
    python3 scripts/lint_skills.py
    python3 scripts/lint_mcps.py
    python3 scripts/lint_instructions.py
