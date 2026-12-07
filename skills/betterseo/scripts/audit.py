#!/usr/bin/env python3
"""betterseo audit script: crawls a local project directory or live URL and reports SEO issues."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "dist",
    "build",
    "out",
    ".venv",
    "venv",
    "__pycache__",
}

HTML_EXTS = {".html", ".htm"}
TEMPLATE_EXTS = {".tsx", ".jsx", ".astro", ".svelte", ".vue", ".php"}

SEVERITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}


@dataclass
class Issue:
    severity: str
    category: str
    location: str
    message: str
    citation: str


class PageHTMLParser(HTMLParser):
    """Lightweight HTML parser extracting SEO-relevant tags."""

    def __init__(self) -> None:
        super().__init__()
        self.titles: list[str] = []
        self._in_title = False
        self._title_buf: list[str] = []
        self.meta_description: str | None = None
        self.canonical: str | None = None
        self.og_tags: set[str] = set()
        self.h1_count = 0
        self.imgs_missing_alt = 0
        self.imgs_total = 0
        self.has_json_ld = False
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "title":
            self._in_title = True
            self._title_buf = []
        elif t == "meta":
            name = attr_map.get("name", "").lower()
            prop = attr_map.get("property", "").lower()
            content = attr_map.get("content", "")
            if name == "description":
                self.meta_description = content
            if prop.startswith("og:"):
                self.og_tags.add(prop)
        elif t == "link":
            rel = attr_map.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical = attr_map.get("href", "")
        elif t == "h1":
            self.h1_count += 1
        elif t == "img":
            self.imgs_total += 1
            if "alt" not in attr_map:
                self.imgs_missing_alt += 1
        elif t == "script":
            if attr_map.get("type", "").lower() == "application/ld+json":
                self.has_json_ld = True
        elif t == "a" and "href" in attr_map:
            self.links.append(attr_map["href"])

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title" and self._in_title:
            self.titles.append("".join(self._title_buf).strip())
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_buf.append(data)


def analyze_html(content: str, location: str) -> list[Issue]:
    """Analyze rendered HTML content and return SEO issues."""
    parser = PageHTMLParser()
    parser.feed(content)
    issues: list[Issue] = []

    if not parser.titles or not parser.titles[0]:
        issues.append(
            Issue(
                "Critical",
                "On-Page",
                location,
                "Missing or empty <title> tag.",
                "Google Search Essentials: Title Links",
            )
        )
    elif len(parser.titles[0]) > 60:
        issues.append(
            Issue(
                "Medium",
                "On-Page",
                location,
                f"<title> is {len(parser.titles[0])} chars (recommended <= 60).",
                "Google Search Essentials: Title Links",
            )
        )

    if parser.meta_description is None or not parser.meta_description.strip():
        issues.append(
            Issue(
                "High",
                "On-Page",
                location,
                "Missing or empty <meta name=\"description\">.",
                "Google Search Essentials: Snippets",
            )
        )
    elif len(parser.meta_description.strip()) > 160:
        issues.append(
            Issue(
                "Low",
                "On-Page",
                location,
                f"Meta description is {len(parser.meta_description.strip())} chars (recommended <= 160).",
                "Google Search Essentials: Snippets",
            )
        )

    if parser.h1_count == 0:
        issues.append(
            Issue(
                "High",
                "On-Page",
                location,
                "Missing <h1> heading.",
                "W3C HTML / On-Page SEO",
            )
        )
    elif parser.h1_count > 1:
        issues.append(
            Issue(
                "Medium",
                "On-Page",
                location,
                f"Multiple <h1> headings found ({parser.h1_count}); prefer 1 per page.",
                "On-Page SEO: Heading Hierarchy",
            )
        )

    if parser.imgs_missing_alt > 0:
        issues.append(
            Issue(
                "High",
                "Accessibility & Images",
                location,
                f"{parser.imgs_missing_alt} <img> tag(s) missing alt attribute.",
                "Google Image SEO / W3C WAI",
            )
        )

    if not parser.canonical:
        issues.append(
            Issue(
                "High",
                "Technical",
                location,
                "Missing <link rel=\"canonical\"> tag.",
                "Google Search: Consolidate Duplicate URLs",
            )
        )

    missing_og = [k for k in ("og:title", "og:description", "og:image") if k not in parser.og_tags]
    if missing_og:
        issues.append(
            Issue(
                "Low",
                "Social",
                location,
                f"Missing Open Graph tags: {', '.join(missing_og)}.",
                "Open Graph Protocol",
            )
        )

    if not parser.has_json_ld:
        issues.append(
            Issue(
                "Medium",
                "Structured Data",
                location,
                "No JSON-LD structured data (<script type=\"application/ld+json\">) detected.",
                "Google Search: Intro to Structured Data",
            )
        )

    return issues


def audit_local_project(root: Path) -> tuple[list[Issue], dict[str, int]]:
    """Scan a local project directory for SEO files and HTML/template issues."""
    issues: list[Issue] = []
    stats = {"files_scanned": 0}

    robots_candidates = [
        root / "robots.txt",
        root / "public" / "robots.txt",
        root / "static" / "robots.txt",
        root / "app" / "robots.ts",
        root / "src" / "app" / "robots.ts",
    ]
    if not any(p.exists() for p in robots_candidates):
        issues.append(
            Issue(
                "Critical",
                "Technical",
                str(root),
                "No robots.txt (or framework robots.ts) found.",
                "RFC 9309 / Google Search Essentials",
            )
        )

    sitemap_candidates = [
        root / "sitemap.xml",
        root / "public" / "sitemap.xml",
        root / "static" / "sitemap.xml",
        root / "app" / "sitemap.ts",
        root / "src" / "app" / "sitemap.ts",
    ]
    has_sitemap = any(p.exists() for p in sitemap_candidates)
    if not has_sitemap:
        pkg = root / "package.json"
        if pkg.exists() and "sitemap" in pkg.read_text(encoding="utf-8", errors="ignore"):
            has_sitemap = True
    if not has_sitemap:
        issues.append(
            Issue(
                "High",
                "Technical",
                str(root),
                "No sitemap.xml or framework sitemap generator found.",
                "sitemaps.org / Google Search Sitemaps",
            )
        )

    llms_candidates = [root / "llms.txt", root / "public" / "llms.txt", root / "static" / "llms.txt"]
    if not any(p.exists() for p in llms_candidates):
        issues.append(
            Issue(
                "Low",
                "AI Search (GEO)",
                str(root),
                "No llms.txt found in project/public root.",
                "llmstxt.org",
            )
        )

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            fpath = Path(dirpath) / fname
            ext = fpath.suffix.lower()
            rel = str(fpath.relative_to(root))
            if ext in HTML_EXTS:
                stats["files_scanned"] += 1
                text = fpath.read_text(encoding="utf-8", errors="ignore")
                issues.extend(analyze_html(text, rel))
            elif ext in TEMPLATE_EXTS:
                stats["files_scanned"] += 1
                text = fpath.read_text(encoding="utf-8", errors="ignore")
                # Heuristic check for <img> without alt in JSX/Astro/Svelte/Vue/PHP
                for match in re.finditer(r"<img\b([^>]*)>", text, re.IGNORECASE | re.DOTALL):
                    attrs = match.group(1)
                    if not re.search(r"\balt\s*=", attrs, re.IGNORECASE):
                        issues.append(
                            Issue(
                                "High",
                                "Accessibility & Images",
                                rel,
                                "<img> element appears to be missing an alt attribute.",
                                "Google Image SEO / W3C WAI",
                            )
                        )
                        break

    return issues, stats


def audit_url(start_url: str, max_pages: int = 10) -> tuple[list[Issue], dict[str, int]]:
    """Crawl up to max_pages internal HTML pages starting from start_url."""
    issues: list[Issue] = []
    parsed_base = urllib.parse.urlparse(start_url)
    base_origin = f"{parsed_base.scheme}://{parsed_base.netloc}"

    for special, sev, msg, cite in [
        ("/robots.txt", "Critical", "robots.txt returned non-200 status.", "RFC 9309"),
        ("/sitemap.xml", "High", "sitemap.xml not found at /sitemap.xml.", "sitemaps.org"),
        ("/llms.txt", "Low", "llms.txt not found at /llms.txt.", "llmstxt.org"),
    ]:
        try:
            req = urllib.request.Request(base_origin + special, headers={"User-Agent": "betterseo-audit/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status >= 400:
                    issues.append(Issue(sev, "Technical", base_origin + special, msg, cite))
        except Exception:
            issues.append(Issue(sev, "Technical", base_origin + special, msg, cite))

    visited: set[str] = set()
    queue: list[str] = [start_url]
    pages_scanned = 0

    while queue and pages_scanned < max_pages:
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "betterseo-audit/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ctype = resp.headers.get("Content-Type", "")
                if "text/html" not in ctype:
                    continue
                html = resp.read().decode("utf-8", errors="ignore")
                pages_scanned += 1
                issues.extend(analyze_html(html, url))
                p = PageHTMLParser()
                p.feed(html)
                for href in p.links:
                    joined = urllib.parse.urljoin(url, href).split("#")[0]
                    if joined.startswith(base_origin) and joined not in visited:
                        queue.append(joined)
        except urllib.error.HTTPError as exc:
            issues.append(Issue("Critical", "Technical", url, f"HTTP {exc.code} error.", "Google Search Essentials"))
        except Exception as exc:
            issues.append(Issue("High", "Technical", url, f"Failed to fetch URL: {exc}", "Google Search Essentials"))

    return issues, {"pages_scanned": pages_scanned}


def format_markdown(target: str, issues: list[Issue], stats: dict[str, int]) -> str:
    """Format issues into a prioritized Markdown SEO report."""
    sorted_issues = sorted(issues, key=lambda i: SEVERITY_ORDER.get(i.severity, 99))
    counts = {sev: sum(1 for i in sorted_issues if i.severity == sev) for sev in SEVERITY_ORDER}

    lines = [
        "# SEO Audit Report",
        "",
        f"- **Target**: `{target}`",
        f"- **Scanned**: {stats}",
        f"- **Summary**: {counts['Critical']} Critical | {counts['High']} High | {counts['Medium']} Medium | {counts['Low']} Low",
        "",
    ]

    if not sorted_issues:
        lines.append("No issues detected by automated checks.")
        return "\n".join(lines) + "\n"

    for sev in SEVERITY_ORDER:
        group = [i for i in sorted_issues if i.severity == sev]
        if not group:
            continue
        lines.append(f"## {sev} ({len(group)})")
        lines.append("")
        for item in group:
            lines.append(f"- **[{item.category}]** `{item.location}` — {item.message} *(Ref: {item.citation})*")
        lines.append("")

    return "\n".join(lines)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit a local project directory or live URL for SEO issues.")
    parser.add_argument("target", nargs="?", default=".", help="Local directory path or http(s) URL (default: .)")
    parser.add_argument("--max-pages", type=int, default=10, help="Max HTML pages to crawl for live URLs")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of Markdown")
    parser.add_argument("--out", help="Optional path to write the report (e.g. SEO-REPORT.md)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.target.startswith(("http://", "https://")):
        issues, stats = audit_url(args.target, max_pages=args.max_pages)
    else:
        root = Path(args.target).resolve()
        if not root.exists():
            print(f"Error: target path does not exist: {root}", file=sys.stderr)
            return 1
        issues, stats = audit_local_project(root)

    if args.json:
        output = json.dumps({"target": args.target, "stats": stats, "issues": [asdict(i) for i in issues]}, indent=2)
    else:
        output = format_markdown(args.target, issues, stats)

    if args.out:
        Path(args.out).write_text(output, encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
