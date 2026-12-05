default:
    @just --list

audit: audit-leaks audit-workflows
    @echo "no Python dependencies"

audit-leaks:
    betterleaks git . --no-banner --redact

audit-workflows:
    zizmor .

check: lint audit test

format:
    @echo "no need for format"

install:
    @echo "no need for install"

lint: lint-skills lint-mcps lint-instructions

lint-instructions:
    python3 scripts/lint_instructions.py

lint-mcps:
    python3 scripts/lint_mcps.py

lint-skills:
    python3 scripts/lint_skills.py

refresh: install update format check

test:
    @echo "no tests"

update:
    @echo "no need for update"
