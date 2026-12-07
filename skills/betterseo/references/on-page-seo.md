# On-Page SEO Reference

Grounded in [Google Search Appearance & Snippets](https://developers.google.com/search/docs/appearance/title-link) and [W3C HTML Accessibility](https://www.w3.org/WAI/tutorials/images/).

## 1. Title Tags (`<title>`)

- **Length**: Keep **≤ 60 characters** (or ~580px) to avoid truncation in SERPs.
- **Uniqueness**: Every indexable page must have a unique `<title>` describing its specific topic.
- **Structure**: `Primary Keyword / Topic — Brand Name`. Put the most important terms first.
- Avoid boilerplate or keyword stuffing.

## 2. Meta Descriptions (`<meta name="description">`)

- **Length**: Keep **≤ 160 characters** (ideal 120–155 chars).
- **Purpose**: Summarize the page value proposition to improve click-through rate (CTR). Include the primary topic naturally.
- Every indexable page should have a unique meta description.

## 3. Headings (`<h1>` – `<h6>`)

- **One `<h1>` per page**: Clearly state the main topic of the page.
- Maintain a logical hierarchy (`h1` -> `h2` -> `h3`) without skipping levels for styling.
- Do not use headings solely for visual sizing; use CSS classes instead.

## 4. Images & `alt` Text

- Every meaningful `<img>` must have a descriptive `alt` attribute describing the image in context (avoid stuffing keywords).
- Decorative images should use empty `alt=""` so screen readers skip them.
- Use descriptive filenames (`blue-running-shoe.webp` instead of `IMG_4921.jpg`).
- Always specify `width` and `height` (or CSS `aspect-ratio`) to prevent layout shifts (CLS).

## 5. URL Structure

- Use lowercase, hyphen-separated words (`/blog/technical-seo-checklist`), avoiding underscores, spaces, uppercase, and opaque query IDs where possible.
- Keep URLs concise and evergreen (avoid dates in URLs if content is updated annually).

## 6. Internal Linking

- Use standard `<a href="/target">` elements (avoid `<div onclick>` or `href="#"`).
- Write descriptive anchor text indicating what the target page is about (avoid "click here" or "read more").
- Ensure important pages are reachable within 3 clicks from the homepage and have no orphan pages.

## 7. Open Graph & Twitter Cards

Include social metadata on every public page:
- `og:title`, `og:description`, `og:type` (`website` or `article`), `og:url`, `og:image` (1200×630px recommended, absolute URL).
- `twitter:card` (`summary_large_image`), `twitter:title`, `twitter:description`, `twitter:image`.

## 8. Internationalization (`hreflang`)

- For multi-language or multi-regional sites, include reciprocal `<link rel="alternate" hreflang="xx-YY" href="...">` tags (or sitemap `xhtml:link`) plus `hreflang="x-default"`.
- Every `hreflang` target must be a canonical `200 OK` URL and must link back to all alternates.
