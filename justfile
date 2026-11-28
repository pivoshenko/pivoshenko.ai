default:
    @just --list

audit: audit-workflows
    @echo "no Python dependencies"

audit-workflows:
    zizmor .github/workflows

check: lint audit test

format:
    @echo "no need for format"

install:
    kst sync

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
    kst sync -u

