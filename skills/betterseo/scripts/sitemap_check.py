#!/usr/bin/env python3
"""betterseo sitemap_check script: validates local or remote XML sitemaps."""

from __future__ import annotations

import argparse
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

MAX_URLS = 50_000
MAX_BYTES = 50 * 1024 * 1024
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})?)?$")


def load_sitemap(target: str) -> bytes:
    """Load sitemap bytes from a local file or HTTP(S) URL."""
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(target, headers={"User-Agent": "betterseo-sitemap-check/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read()
    return Path(target).read_bytes()


def validate_sitemap(raw: bytes, verify_urls: bool = False) -> list[str]:
    """Validate XML sitemap structure, limits, and optionally URL status codes."""
    errors: list[str] = []
    if len(raw) > MAX_BYTES:
        errors.append(f"Critical: Sitemap exceeds 50 MB uncompressed limit ({len(raw)} bytes).")

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"Critical: Malformed XML: {exc}"]

    tag = root.tag.split("}")[-1]
    if tag not in {"urlset", "sitemapindex"}:
        errors.append(f"Critical: Root element must be <urlset> or <sitemapindex>, found <{tag}>.")

    locs: list[str] = []
    seen: set[str] = set()

    for elem in root:
        for child in elem:
            cname = child.tag.split("}")[-1]
            text = (child.text or "").strip()
            if cname == "loc":
                if not text.startswith(("http://", "https://")):
                    errors.append(f"High: Invalid <loc> URL (must be absolute http/https): {text}")
                elif text.startswith("http://"):
                    errors.append(f"Medium: Non-HTTPS URL in sitemap: {text}")
                if text in seen:
                    errors.append(f"Medium: Duplicate <loc> in sitemap: {text}")
                seen.add(text)
                locs.append(text)
            elif cname == "lastmod" and text and not ISO_DATE_RE.match(text):
                errors.append(f"Low: Invalid <lastmod> ISO 8601 format: {text}")

    if len(locs) > MAX_URLS:
        errors.append(f"Critical: Sitemap contains {len(locs)} URLs (max {MAX_URLS} per file).")

    if verify_urls:
        for url in locs:
            try:
                req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "betterseo-sitemap-check/1.0"})
                with urllib.request.urlopen(req, timeout=10) as resp:
                    if resp.status != 200:
                        errors.append(f"High: {url} returned HTTP {resp.status} (sitemap should only list 200 OK URLs).")
            except Exception as exc:
                errors.append(f"High: {url} failed check ({exc}).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an XML sitemap file or URL.")
    parser.add_argument("target", help="Path to sitemap.xml or https:// URL")
    parser.add_argument("--verify-urls", action="store_true", help="Send HTTP HEAD requests to verify 200 OK status")
    args = parser.parse_args()

    try:
        raw = load_sitemap(args.target)
    except Exception as exc:
        print(f"Error loading sitemap: {exc}", file=sys.stderr)
        return 1

    issues = validate_sitemap(raw, verify_urls=args.verify_urls)
    if not issues:
        print("OK: Sitemap passed all checks.")
        return 0

    for issue in issues:
        print(f"- {issue}")
    return 1 if any(i.startswith("Critical:") for i in issues) else 0


if __name__ == "__main__":
    raise SystemExit(main())
