<div align="center">

![betterseo — Best-practice SEO skill for AI coding agents by Mudit Kumar](assets/cover.jpg)

# betterseo

**Best-practice SEO skill for AI coding agents — Claude Code, Codex CLI, Google Antigravity, and any `SKILL.md` / `AGENTS.md` agent.**

[![GitHub stars](https://img.shields.io/github/stars/muditkumarprajapati/betterseo?style=flat-square)](https://github.com/muditkumarprajapati/betterseo/stargazers)
[![GitHub license](https://img.shields.io/github/license/muditkumarprajapati/betterseo?style=flat-square)](LICENSE)
[![CI Lint](https://img.shields.io/github/actions/workflow/status/muditkumarprajapati/betterseo/lint.yml?style=flat-square&label=lint)](https://github.com/muditkumarprajapati/betterseo/actions/workflows/lint.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-ff7a00?style=flat-square)](https://agentskills.io)
[![npm](https://img.shields.io/badge/npm-betterseo-cb3837?style=flat-square)](package.json)

[Quick Install](#quick-install) • [Demo](#-betterseo-setup-demo) • [Commands](#commands) • [Manual Install](#manual-install-per-agent) • [Contributing](#contributing)

</div>

---

## What is `betterseo`?

`betterseo` is a cross-agent SEO engineering skill (`SKILL.md` + `AGENTS.md` + Python audit scripts + Schema.org templates) that turns AI coding agents into standards-compliant SEO engineers.

- **Framework-aware**: Auto-detects Next.js (App & Pages Router), Astro, Nuxt, SvelteKit, WordPress, or plain HTML.
- **Evidence-based**: Every finding cites Google Search Essentials, Core Web Vitals (`LCP`, `INP`, `CLS`), Schema.org, or RFC 9309.
- **White-hat only**: Never recommends keyword stuffing, hidden text, link schemes, or fake reviews.
- **Safe by default**: Never overwrites existing files without showing a diff and asking confirmation first.
- **Progressive disclosure**: Keeps `SKILL.md` lightweight (~115 lines) and loads detailed checklists from `references/` only when needed.

---

## Quick Install

### One-Liner (`npx`)

```bash
# Auto-detect installed agents and install globally
npx betterseo

# Or install into the current project only
npx betterseo --project
```

### macOS / Linux (`curl | bash`)

```bash
curl -fsSL https://raw.githubusercontent.com/muditkumarprajapati/betterseo/main/install.sh | bash
```

### Windows (PowerShell)

```powershell
git clone https://github.com/muditkumarprajapati/betterseo.git
cd betterseo
.\install.ps1
```

> **Tip:** Both `install.sh` and `install.ps1` support `--project` / `-Project`, `--agent` / `-Agent <auto|claude|codex|antigravity|all>`, and `--dry-run` / `-DryRun`.

---

## `/betterseo setup` Demo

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

| Command | Description |
| :--- | :--- |
| `/betterseo setup` | Detects framework, asks 5 short questions, writes `betterseo.config.json`, sets up `robots.txt`, sitemap, canonicals, meta/OG/Twitter, JSON-LD, `llms.txt`, 404/redirect check, and generates `SEO-REPORT.md`. |
| `/betterseo audit` | Audits a local project directory or live `https://` URL using `scripts/audit.py` and `scripts/sitemap_check.py`, reporting issues by severity with citations. |
| `/betterseo fix` | Walks through prioritized fixes (`Critical` → `High` → `Medium` → `Low`), showing diffs and asking confirmation before editing existing files. |
| `/betterseo keywords` | Maps primary, secondary, and long-tail keywords to search intent and flags cannibalization risks. |
| `/betterseo schema` | Generates or audits valid Schema.org JSON-LD (`Article`, `Product`, `FAQPage`, `LocalBusiness`, `Organization`, `BreadcrumbList`). |
| `/betterseo report` | Generates or refreshes `SEO-REPORT.md` with an executive summary and prioritized action items. |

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

## Medium (1)
- **[Structured Data]** `src/pages/pricing.html` — No JSON-LD structured data detected. *(Ref: Google Search: Intro to Structured Data)*

## Low (1)
- **[AI Search (GEO)]** `.` — No llms.txt found in project/public root. *(Ref: llmstxt.org)*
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

## Repository Structure

```text
betterseo/
├── assets/cover.jpg
├── bin/cli.js                  # npx / npm CLI entry point
├── install.sh                  # macOS / Linux installer
├── install.ps1                 # Windows PowerShell installer
├── skills/betterseo/
│   ├── SKILL.md                # Core cross-agent skill instructions
│   ├── references/             # Progressive-disclosure SEO guides
│   ├── scripts/                # audit.py & sitemap_check.py (stdlib only)
│   └── templates/              # robots.txt, sitemap.xml, JSON-LD schemas
├── adapters/
│   ├── claude/                 # Claude Code skill + slash command + CLAUDE.md
│   ├── codex/                  # Codex CLI AGENTS.md + skill
│   └── antigravity/            # Antigravity skill + compatibility workflow
└── .github/workflows/lint.yml
```

---

## Contributing

1. Fork the repository and create a feature branch.
2. Keep `skills/betterseo/SKILL.md` under 500 lines; put detailed guidance in `skills/betterseo/references/`.
3. Cite official documentation (Google Search Essentials, web.dev, Schema.org, RFCs) for every rule.
4. Run the local validation checks before opening a PR:
   ```bash
   python3 -m py_compile skills/betterseo/scripts/*.py
   node --check bin/cli.js
   bash -n install.sh
   ```

## License

[MIT](LICENSE) © Mudit Kumar
