---
description: Run betterseo (setup, audit, fix, keywords, schema, report) on this website project.
argument-hint: "[setup|audit|fix|keywords|schema|report]"
---

Run the `betterseo` skill workflow for subcommand: `$ARGUMENTS` (default to `audit` if empty).

1. Load `~/.claude/skills/betterseo/SKILL.md` (or `.claude/skills/betterseo/SKILL.md` if project-local).
2. Follow the exact workflow for the requested subcommand (`setup`, `audit`, `fix`, `keywords`, `schema`, `report`), loading only relevant files from `references/`.
3. Never overwrite existing files without showing a diff and asking first.
