# SEO Instructions (betterseo)

When performing SEO work or when the user invokes `$betterseo` or `/betterseo`:
1. Load the `betterseo` skill from `.codex/skills/betterseo/SKILL.md` (or `~/.codex/skills/betterseo/SKILL.md` / `.agents/skills/betterseo/SKILL.md`).
2. Support subcommands: `setup`, `audit`, `fix`, `keywords`, `schema`, `report`.
3. Follow Google Search Essentials and Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`).
4. Enforce one `<h1>` per page, unique `<title>` (<= 60 chars), unique meta description (<= 160 chars), descriptive `alt` text, canonical tags, and clean URLs.
5. Never recommend black-hat tactics. Cite the rule or doc behind each recommendation.
6. Never overwrite existing files without showing a diff and asking the user first.
