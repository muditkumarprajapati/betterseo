# Structured Data (JSON-LD) Reference

Grounded in [Google Search Structured Data Guidelines](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) and [Schema.org](https://schema.org/).

## Core Rules

1. **Format**: Prefer **JSON-LD** inside `<script type="application/ld+json">` (placed in `<head>` or `<body>`).
2. **Parity**: Structured data **must** accurately represent content visible on the page. Never mark up hidden content, fake reviews, or misleading prices.
3. **Absolute URLs**: Always use full `https://` URLs for `url`, `image`, `logo`, and `@id`.
4. **Validation**: Test with [Google Rich Results Test](https://search.google.com/test/rich-results) and [Schema Markup Validator](https://validator.schema.org/).

## Recommended Schemas by Page Type

| Page / Site Type | Primary Schema(s) | Template |
| :--- | :--- | :--- |
| Homepage / Brand | `Organization` + `WebSite` | — |
| Blog / News / Guide | `Article` / `BlogPosting` + `BreadcrumbList` | `templates/schema-article.json` |
| E-commerce Product | `Product` (`Offer`, `AggregateRating` only if real reviews exist) | `templates/schema-product.json` |
| FAQ Section | `FAQPage` | `templates/schema-faq.json` |
| Local Business | `LocalBusiness` (or specific subtype like `Dentist`, `Restaurant`) | See `references/local-seo.md` |

## Framework Placement

- **Next.js App Router**: Render `<script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />` in Server Components (escape `<` as `\u003c` if user input is included).
- **Astro**: `<script type="application/ld+json" set:html={JSON.stringify(jsonLd)} />`.
- **SvelteKit**: `{@html `<script type="application/ld+json">${JSON.stringify(jsonLd)}</script>`}`.
- **Plain HTML**: Standard `<script type="application/ld+json">...</script>` in `<head>`.
