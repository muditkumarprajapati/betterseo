# Core Web Vitals Reference

Grounded in [web.dev/articles/vitals](https://web.dev/articles/vitals).

## Target Thresholds (75th Percentile Field Data)

| Metric | Measures | Good | Needs Improvement | Poor |
| :--- | :--- | :--- | :--- | :--- |
| **LCP** (Largest Contentful Paint) | Loading performance | `<= 2.5s` | `2.5s – 4.0s` | `> 4.0s` |
| **INP** (Interaction to Next Paint) | Responsiveness | `<= 200ms` | `200ms – 500ms` | `> 500ms` |
| **CLS** (Cumulative Layout Shift) | Visual stability | `<= 0.1` | `0.1 – 0.25` | `> 0.25` |

## 1. Optimizing LCP

- **Do not lazy-load the LCP image**: Never put `loading="lazy"` on above-the-fold hero images. Use `fetchpriority="high"` (or Next.js `<Image priority />`).
- **Preload critical resources**: `<link rel="preload" as="image" href="...">` for CSS background hero images; `<link rel="preload" as="font" crossorigin>` for primary webfonts.
- **Image formats & sizing**: Serve AVIF/WebP with responsive `srcset` and `sizes`.
- **Reduce TTFB**: Use SSG/ISR, edge caching, and avoid render-blocking `<script>` tags in `<head>` (use `defer` or `async`).

## 2. Optimizing INP

- **Break up long main-thread tasks** (> 50ms) using `scheduler.yield()` or `setTimeout(..., 0)` where needed.
- **Minimize client JS bundle size**: Prefer Server Components (Next.js), Islands (Astro), and code-splitting for heavy interactive widgets.
- **Defer third-party scripts**: Load analytics/chat widgets with `defer` or `next/script` `strategy="lazyOnload"`.

## 3. Optimizing CLS

- **Always set explicit `width` and `height`** (or CSS `aspect-ratio`) on `<img>`, `<video>`, `<iframe>`, and ad/embed containers.
- **Reserve space for dynamic UI**: Avoid injecting banners, cookie bars, or skeletons that push down existing content after initial paint.
- **Font loading**: Use `font-display: swap` (or `optional`) and size-adjusted fallback fonts (`next/font`).
