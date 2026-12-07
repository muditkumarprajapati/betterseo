# betterseo

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Agent%20Skills-SKILL.md-purple.svg)](https://agentskills.io)
[![npm](https://img.shields.io/badge/npm-betterseo-cb3837.svg)](package.json)
[![Lint](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF.svg)](.github/workflows/lint.yml)

**betterseo** is a cross-agent SEO engineering skill (`SKILL.md` + `AGENTS.md` + scripts + templates) that turns **Claude Code**, **Codex CLI**, **Google Antigravity**, and any `SKILL.md`-compatible coding agent into a standards-compliant SEO engineer.

It enforces Google Search Essentials, Core Web Vitals (`LCP`, `INP`, `CLS`), Schema.org JSON-LD, and AI Search / GEO (`llms.txt`)—with zero black-hat tactics and diff-before-overwrite safety.

---

## Quick Install

### One-Liner (npm / npx)

```bash
# Auto-detect installed agents and install globally
npx betterseo

# Or install into the current project only
npx betterseo --project
```

### One-Liner (macOS / Linux)

```bash
curl -fsSL https://raw.githubusercontent.com/muditkumarprajapati/betterseo/main/install.sh | bash
```

### Windows (PowerShell)

```powershell
git clone https://github.com/muditkumarprajapati/betterseo.git
cd betterseo
.\install.ps1
```

---

## Demo: `/betterseo setup`

Type `/betterseo setup` in your agent's terminal:

```text
> /betterseo setup

Detected framework: Next.js 15 (App Router, package.json)

Quick questions to configure betterseo.config.json:
1. Canonical site URL?        -> https://acme.dev
2. Business / site type?      -> SaaS
3. Target country & language? -> US / en
4. Main keywords (3-5)?       -> developer analytics, api monitoring, error tracking
5. Competitors (optional)?    -> sentry.io, datadoghq.com

Writing betterseo.config.json...
Proposed SEO baseline (showing diffs before any overwrite):
  + app/robots.ts
  + app/sitemap.ts
  + public/llms.txt
  ~ app/layout.tsx (metadataBase, canonical, OG/Twitter, Organization JSON-LD)
  ~ app/not-found.tsx (404 check)

Running baseline audit...
Wrote SEO-REPORT.md (1 Critical, 2 High, 3 Medium, 1 Low)
```

---

## Commands

| Command | What It Does |
| :--- | :--- |
| `/betterseo setup` | Detects framework, asks 5 short questions, writes `betterseo.config.json`, sets up `robots.txt`, sitemap, canonicals, meta/OG/Twitter, JSON-LD, `llms.txt`, 404 check, and writes `SEO-REPORT.md`. |
| `/betterseo audit` | Audits the local project or a live URL (`scripts/audit.py` + `sitemap_check.py`) and groups issues by severity with citations. |
| `/betterseo fix` | Walks through prioritized fixes (`Critical` -> `Low`), showing diffs and asking confirmation before editing any existing file. |
| `/betterseo keywords` | Maps primary/secondary/long-tail keywords to search intent and identifies cannibalization risks. |
| `/betterseo schema` | Generates or audits Schema.org JSON-LD (`Article`, `Product`, `FAQPage`, `LocalBusiness`, `Organization`). |
| `/betterseo report` | Generates or refreshes `SEO-REPORT.md` with executive summary and prioritized action items. |

---

## Example `SEO-REPORT.md` Output

```markdown
# SEO Audit Report

- **Target**: `.`
- **Scanned**: {'files_scanned': 14}
- **Summary**: 1 Critical | 2 High | 1 Medium | 1 Low

## Critical (1)
- **[Technical]** `.` — No robots.txt (or framework robots.ts) found. *(Ref: RFC 9309 / Google Search Essentials)*

## High (2)
- **[On-Page]** `src/pages/pricing.html` — Missing <meta name="description">. *(Ref: Google Search Essentials: Snippets)*
- **[Technical]** `src/pages/pricing.html` — Missing <link rel="canonical"> tag. *(Ref: Google Search: Consolidate Duplicate URLs)*
```

---

## Manual Install per Agent

### Claude Code
- **Global**: Copy `skills/betterseo/` to `~/.claude/skills/betterseo/` and `adapters/claude/commands/betterseo.md` to `~/.claude/commands/betterseo.md`.
- **Project**: Copy to `.claude/skills/betterseo/` and `.claude/commands/betterseo.md`.

### Codex CLI
- **Global**: Copy `skills/betterseo/` to `~/.codex/skills/betterseo/` (or `~/.agents/skills/betterseo/`).
- **Project**: Copy to `.codex/skills/betterseo/` (or `.agents/skills/betterseo/`) and append `adapters/codex/AGENTS.md` to your `AGENTS.md`.

### Google Antigravity
- **Global**: Copy `skills/betterseo/` to `~/.gemini/config/skills/betterseo/` (and/or `~/.agents/skills/betterseo/`).
- **Project**: Copy to `.agents/skills/betterseo/`.

---

## Contributing

1. Fork the repo and create a feature branch.
2. Keep `skills/betterseo/SKILL.md` under 500 lines; put detailed guidance in `skills/betterseo/references/`.
3. Cite official docs (Google Search Essentials, web.dev, Schema.org, RFCs) for every rule.
4. Run CI checks locally before opening a PR:
   ```bash
   python3 -m py_compile skills/betterseo/scripts/*.py
   node --check bin/cli.js
   bash -n install.sh
   ```

## License

[MIT](LICENSE)
