# Technical SEO Reference

Ground all technical recommendations in [Google Search Essentials](https://developers.google.com/search/docs/essentials) and [RFC 9309 (Robots Exclusion Protocol)](https://www.rfc-editor.org/rfc/rfc9309).

## 1. Crawlability & `robots.txt`

- Place `robots.txt` at the root (`https://example.com/robots.txt`).
- Never block CSS, JS, or image assets needed to render the page ([Google: How Googlebot renders](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)).
- Remember: `robots.txt` controls **crawling**, not **indexing**. To prevent indexing of a URL, use `<meta name="robots" content="noindex">` or the `X-Robots-Tag: noindex` HTTP header (and do not block it in `robots.txt`, otherwise crawlers cannot see the `noindex` directive).
- Include `Sitemap: https://example.com/sitemap.xml` at the bottom.

## 2. XML Sitemaps

- Follow [sitemaps.org protocol](https://www.sitemaps.org/protocol.html): max 50,000 URLs and 50 MB uncompressed per file; use a sitemap index for larger sites.
- Include only **canonical, indexable, 200 OK** URLs. Exclude `noindex`, redirected (`3xx`), or error (`4xx`/`5xx`) URLs.
- Use `<lastmod>` in ISO 8601 format (`YYYY-MM-DD`) only when content meaningfully changes. Google ignores `<priority>` and `<changefreq>`.

### Framework Sitemap Patterns
- **Next.js App Router**: `app/sitemap.ts` exporting `MetadataRoute.Sitemap`.
- **Astro**: `@astrojs/sitemap` integration in `astro.config.mjs` (set `site` property).
- **Nuxt**: `@nuxtjs/sitemap` module.
- **SvelteKit**: `src/routes/sitemap.xml/+server.ts` returning `application/xml`.
- **WordPress**: Native `/wp-sitemap.xml` (WP 5.5+) or Yoast/RankMath.

## 3. Canonicalization

- Every indexable page should have a self-referencing `<link rel="canonical" href="https://example.com/path">` using an **absolute URL** matching the preferred protocol (`https://`) and host (`www` vs apex).
- Avoid pointing canonicals to redirected or 404 URLs.
- **Next.js App Router**: Set `metadataBase: new URL('https://example.com')` in root `app/layout.tsx` and `alternates: { canonical: './' }` or per-page canonical.

## 4. HTTP Status Codes & Redirects

- `200 OK`: Normal indexable page.
- `301` / `308`: Permanent redirect (preferred for URL migrations; avoid chains > 1 hop).
- `302` / `307`: Temporary redirect.
- `404` / `410`: Missing or permanently removed content. Serve a helpful custom 404 page with navigation links and HTTP `404` status (avoid "soft 404s" returning `200` on missing pages).
- `5xx`: Server errors; sustained `5xx` causes de-indexing.

## 5. Security & Rendering

- Enforce HTTPS with HSTS and redirect `http://` -> `https://` (`301`/`308`).
- Ensure critical content and links are present in SSR/SSG HTML rather than hidden behind client-only clicks or infinite scroll without `<a href>` pagination.
