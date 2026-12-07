---
name: betterseo
description: >-
  Best-practice SEO auditing, setup, technical fixes, keyword strategy,
  structured data (JSON-LD), and AI search (GEO / llms.txt) optimization for
  website projects. Use when the user runs /betterseo (setup, audit, fix,
  keywords, schema, report) or asks to improve search rankings, metadata,
  sitemaps, Core Web Vitals, or structured data.
license: MIT
compatibility: Works with Claude Code, Codex CLI, Google Antigravity, and any Agent Skills / AGENTS.md compatible agent. Python 3.8+ optional for audit scripts.
metadata:
  author: betterseo
  version: "1.0.0"
---

# betterseo

Cross-agent SEO engineering skill grounded in Google Search Essentials, Schema.org, and Core Web Vitals.

## Core Quality Rules

1. **Google Search Essentials & Core Web Vitals**: Align all technical and content work with [Google Search Essentials](https://developers.google.com/search/docs/essentials) and target "Good" Core Web Vitals: `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1` ([web.dev/vitals](https://web.dev/articles/vitals)).
2. **On-Page Fundamentals**:
   - Exactly **one `<h1>`** per page matching user intent.
   - Unique `<title>` (**≤ 60 chars**) and `<meta name="description">` (**≤ 160 chars**).
   - Descriptive `alt` attributes on all meaningful `<img>` elements (empty `alt=""` for decorative images).
   - Clean, lowercase, hyphenated URLs; self-referencing `<link rel="canonical">`.
   - Purposeful internal linking with descriptive anchor text.
   - `<link rel="alternate" hreflang="...">` (plus `x-default`) for multi-language/regional sites.
3. **Zero Black-Hat Tactics**: NEVER recommend or implement keyword stuffing, hidden/cloaked text, doorway pages, link schemes/PBNs, automated spam, or fake reviews/ratings.
4. **Evidence-Based Recommendations**: Cite the specific rule, spec, or doc (e.g., Google Search Essentials, web.dev, Schema.org, RFC 9309) behind every recommendation.
5. **Safe Edits (Diff-Before-Overwrite)**: **Never overwrite an existing file without first showing the proposed diff and asking the user for confirmation.**
6. **Progressive Disclosure**: Load only the relevant file from `references/` for the current task—do not read all references upfront.

## Reference Map (Load On Demand)

- Technical crawlability, indexing, canonicals, redirects, status codes: [references/technical-seo.md](references/technical-seo.md)
- Titles, meta, headings, images, URLs, internal links, hreflang: [references/on-page-seo.md](references/on-page-seo.md)
- JSON-LD schemas (Article, Product, FAQ, Organization, Breadcrumb): [references/structured-data.md](references/structured-data.md)
- LCP, INP, CLS diagnostics & framework fixes: [references/core-web-vitals.md](references/core-web-vitals.md)
- Keyword research, search intent, E-E-A-T, content gaps: [references/content-and-keywords.md](references/content-and-keywords.md)
- Google Business Profile, NAP consistency, LocalBusiness schema: [references/local-seo.md](references/local-seo.md)
- AI Search / GEO (`llms.txt`, citation-ready content, AI crawlers): [references/ai-search-geo.md](references/ai-search-geo.md)

## Commands

Parse the subcommand after `/betterseo` (default to `audit` if none is given):

### `/betterseo setup`

Run this interactive end-to-end onboarding workflow:

1. **Detect Framework**: Inspect `package.json`, `astro.config.*`, `next.config.*`, `nuxt.config.*`, `svelte.config.*`, `wp-config.php` / `style.css`, or root `*.html` files to identify the stack (Next.js App/Pages Router, Astro, Nuxt, SvelteKit, WordPress, plain HTML, etc.).
2. **Ask Short Discovery Questions** (one concise batch):
   - Canonical **Site URL** (e.g., `https://example.com`)
   - **Business / Site Type** (SaaS, e-commerce, blog/media, local business, portfolio, docs)
   - **Target Country & Language** (e.g., `US / en`, `DE / de`)
   - **Main Keywords** (3–5 primary topics or terms)
   - **Competitors** (1–3 competitor domains, optional)
3. **Generate `betterseo.config.json`**: Write the configuration in the project root (show diff if it already exists):
   ```json
   {
     "siteUrl": "https://example.com",
     "businessType": "saas",
     "locale": "en-US",
     "language": "en",
     "country": "US",
     "framework": "nextjs-app",
     "keywords": ["primary keyword", "secondary keyword"],
     "competitors": ["competitor.com"],
     "aiSearch": { "llmsTxt": true }
   }
   ```
4. **Implement Framework-Appropriate Baseline** (show diff and ask before overwriting any existing file; use `templates/` as starting points):
   - `robots.txt` (or Next.js `app/robots.ts`)
   - Sitemap generation (`sitemap.xml`, `@astrojs/sitemap`, `app/sitemap.ts`, etc.)
   - Canonical tags (`<link rel="canonical">` / `metadataBase` + `alternates.canonical`)
   - Meta, Open Graph (`og:*`), and Twitter Card tags
   - JSON-LD structured data (`Organization` / `WebSite` + page-appropriate schema)
   - `llms.txt` in public/static root (see [references/ai-search-geo.md](references/ai-search-geo.md))
   - 404 page & redirect configuration check
5. **Run Baseline Audit & Write `SEO-REPORT.md`**:
   - Run `python scripts/audit.py .` (and `python scripts/sitemap_check.py` if a sitemap exists) if Python 3 is available, plus manual code inspection.
   - Write `SEO-REPORT.md` in the project root with a prioritized fix list grouped by **Critical**, **High**, **Medium**, and **Low**, citing evidence for each finding.

### `/betterseo audit`

1. Read `betterseo.config.json` if present (otherwise inspect project files directly).
2. Run `python scripts/audit.py <target>` (local directory or URL) and `python scripts/sitemap_check.py <sitemap_path_or_url>`.
3. Load relevant `references/` docs for detected issues.
4. Present findings grouped by **Critical / High / Medium / Low** with file paths, line numbers, and citations.

### `/betterseo fix`

1. Read `SEO-REPORT.md` or run a quick audit to identify issues.
2. Propose fixes starting from **Critical** -> **High** -> **Medium** -> **Low**.
3. **Always show the diff and ask for confirmation before modifying existing files.**
4. Re-run `scripts/audit.py` after applying fixes to verify resolution.

### `/betterseo keywords`

1. Load [references/content-and-keywords.md](references/content-and-keywords.md).
2. Use `betterseo.config.json` (or ask for niche, audience, and competitors).
3. Map primary, secondary, and long-tail keywords to search intent (informational, commercial, transactional, navigational) and existing/planned URLs. Identify cannibalization risks.

### `/betterseo schema`

1. Load [references/structured-data.md](references/structured-data.md) and inspect `templates/schema-*.json`.
2. Audit existing JSON-LD or generate valid Schema.org JSON-LD (`Article`, `Product`, `FAQPage`, `LocalBusiness`, `Organization`, `BreadcrumbList`) matching visible page content.
3. Remind the user to validate with Google Rich Results Test.

### `/betterseo report`

1. Run `scripts/audit.py` and `scripts/sitemap_check.py` (if applicable).
2. Generate or update `SEO-REPORT.md` with an executive summary, score/issue counts by severity, prioritized action items with file/URL locations, and citations.
