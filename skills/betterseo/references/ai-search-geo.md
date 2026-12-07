# AI Search / GEO (Generative Engine Optimization) Reference

Optimizing websites for AI answer engines (ChatGPT Search, Perplexity, Google AI Overviews, Claude) alongside traditional search.

## 1. `llms.txt` Specification

Place `/llms.txt` at the site root (`https://example.com/llms.txt`) following the [llmstxt.org](https://llmstxt.org/) proposal:

```markdown
# Site Name

> Concise 1–2 sentence summary of what the site/product does and who it serves.

## Documentation & Core Pages
- [Getting Started](https://example.com/docs/getting-started): Setup and quickstart guide.
- [Pricing](https://example.com/pricing): Plans and billing details.

## Optional
- [Changelog](https://example.com/changelog): Release history.
```

- Keep descriptions factual and concise.
- Link to clean Markdown or well-structured HTML pages.

## 2. AI Crawler Access (`robots.txt`)

Decide intentionally whether to allow AI search/retrieval bots in `robots.txt`:
- Search/citation bots: `OAI-SearchBot`, `PerplexityBot`, `Google-Extended`, `Claude-SearchBot`.
- Training-only bots (if user wishes to opt out): `GPTBot`, `CCBot`, `ClaudeBot`.
Always confirm the user's preference before blocking any crawler.

## 3. Citation-Ready Content Structure

- **Direct Answer Leads**: Start key sections with a clear 1–3 sentence summary answering the heading's question before diving into details.
- **Structured Formatting**: Use clean Markdown/HTML tables, bullet lists, and explicit definitions—LLMs extract structured facts more reliably than dense prose.
- **Entity Clarity & Provenance**: Use `Organization` / `Person` JSON-LD, clear `dateModified`, original statistics, and primary-source citations.
- **SSR / Static HTML**: Ensure main content is in the initial HTML response; many AI fetchers do not execute heavy client-side JavaScript.
