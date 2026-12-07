---
name: betterseo
description: >-
  Best-practice SEO auditing, setup, technical fixes, keyword strategy,
  structured data (JSON-LD), and AI search (GEO / llms.txt) optimization for
  website projects. Use when the user runs /betterseo (setup, audit, fix,
  keywords, schema, report) or asks to improve search rankings, metadata,
  sitemaps, Core Web Vitals, or structured data.
argument-hint: "[setup|audit|fix|keywords|schema|report]"
---

# betterseo (Claude Code Adapter)

Command invoked: `/betterseo $ARGUMENTS`

Follow all instructions in the core skill (`SKILL.md`), using `references/`, `scripts/`, and `templates/` in this skill directory:
- If `$ARGUMENTS` starts with `setup`, run the 6-step `/betterseo setup` workflow.
- If `$ARGUMENTS` starts with `audit` (or is empty), run `/betterseo audit`.
- If `$ARGUMENTS` starts with `fix`, `keywords`, `schema`, or `report`, run the corresponding subcommand.
- Always show a diff and ask for confirmation before overwriting any existing file.
- Cite Google Search Essentials, web.dev, Schema.org, or RFC 9309 behind every recommendation.
