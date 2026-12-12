#!/usr/bin/env python3
"""Site-wide page lint for public/, the served tree. Runs in pre-push and CI.

Every indexable page must have:
  - GA4 (G-L34V5ZL59H)                    -> fix: node scripts/ensure-site-chrome.mjs
  - pvuv.ai analytics (gUFWPdL2)          -> fix: same script
  - a self-referencing canonical on www
  - <header class="site-header">, <footer class="site-footer"> and /assets/navigation.js
  - at least one JSON-LD block
Every internal link (href="/...") on any page must:
  - resolve to a file in public/ (no 404s)
  - not be a source in redirects/redirects.csv (link the final URL, not a hop)
And public/ must not contain meta-refresh stub pages: redirects live in Cloudflare.

  python3 scripts/check-pages.py
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(ROOT, "public")
ORIGIN = "https://www.cursive-text-generator.net"
SKIP_DIRS = {"assets", "extension", "fonts"}
SKIP_FILES = re.compile(r"^(startupranking|yandex_|google)")
GA_ID = "G-L34V5ZL59H"
PVUV_ID = "gUFWPdL2"


def url_path(rel):
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def resolves(href):
    p = href.split("#")[0].split("?")[0]
    if p == "":
        return True
    rel = p.lstrip("/")
    if p.endswith("/") or rel == "":
        return os.path.isfile(os.path.join(SITE_DIR, rel, "index.html"))
    return os.path.isfile(os.path.join(SITE_DIR, rel))


def main():
    with open(os.path.join(ROOT, "redirects", "redirects.csv"), newline="", encoding="utf-8") as f:
        redirect_src = {r["source"]: r["target"] for r in csv.DictReader(f)}
    problems = []
    pages = 0
    for dp, dn, fn in os.walk(SITE_DIR):
        dn[:] = [d for d in dn if not (dp == SITE_DIR and d in SKIP_DIRS)]
        for name in fn:
            if not name.endswith(".html") or SKIP_FILES.match(name):
                continue
            path = os.path.join(dp, name)
            rel = os.path.relpath(path, SITE_DIR)
            html = open(path, encoding="utf-8", errors="ignore").read()
            if 'http-equiv="refresh"' in html.lower():
                # Fallback stub, allowed only while the host does not run nginx.conf (it is
                # then the only thing answering this URL). It must agree with the table.
                m = re.search(r'http-equiv="refresh"\s+content="0;\s*url=([^"]+)"', html, re.I)
                src = url_path(rel)
                if src not in redirect_src:
                    problems.append(f"{rel}: meta-refresh stub with no row in redirects/redirects.csv")
                elif not m or m.group(1) != redirect_src[src]:
                    problems.append(f"{rel}: stub points to {m.group(1) if m else '?'}, table says {redirect_src[src]}")
                continue
            for href in set(re.findall(r'href="(/[^"]*)"', html)):
                if href.startswith("//"):
                    continue
                p = href.split("#")[0].split("?")[0]
                if p in redirect_src:
                    problems.append(f"{rel}: links {href}, which redirects to {redirect_src[p]}")
                elif not resolves(href):
                    problems.append(f"{rel}: links {href}, which is not a file in public/ (404)")
            noindex = re.search(r'<meta[^>]+name="robots"[^>]*noindex', html, re.I)
            if noindex or name == "404.html":
                continue
            pages += 1
            if GA_ID not in html:
                problems.append(f"{rel}: no GA4 (run node scripts/ensure-site-chrome.mjs)")
            if html.count(PVUV_ID) != 1:
                problems.append(f"{rel}: pvuv tag found {html.count(PVUV_ID)} times, want 1 (run node scripts/ensure-site-chrome.mjs)")
            m = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', html)
            want = ORIGIN + url_path(rel)
            if not m:
                problems.append(f"{rel}: no canonical")
            elif m.group(1) != want:
                problems.append(f"{rel}: canonical {m.group(1)} is not {want}")
            for pattern, label in ((r'class="[^"]*\bsite-header\b', "site header"), (r'class="[^"]*\bsite-footer\b', "site footer"),
                                   (r"/assets/navigation\.js", "navigation.js"), (r"application/ld\+json", "JSON-LD")):
                if not re.search(pattern, html):
                    problems.append(f"{rel}: no {label}")
    # sitemap.xml and the IndexNow queue may only list live, indexable, non-redirecting URLs.
    for reg in ("sitemap.xml", "indexnow-urls.txt"):
        text = open(os.path.join(SITE_DIR, reg), encoding="utf-8").read()
        for p in re.findall(re.escape(ORIGIN) + r"(/[^<\s]*)", text):
            if p in redirect_src:
                problems.append(f"{reg}: lists {p}, which redirects to {redirect_src[p]}")
            elif not resolves(p):
                problems.append(f"{reg}: lists {p}, which is not a file in public/ (404)")
    # The header, sub-nav and footer columns come from navigation.js: lint its links too.
    nav = open(os.path.join(SITE_DIR, "assets", "navigation.js"), encoding="utf-8").read()
    for href in sorted(set(re.findall(r'\[\s*"[^"]+",\s*"(/[^"]*)"\s*\]', nav))):
        if href in redirect_src:
            problems.append(f"assets/navigation.js: links {href}, which redirects to {redirect_src[href]}")
        elif not resolves(href):
            problems.append(f"assets/navigation.js: links {href}, which is not a file in public/ (404)")
    if problems:
        print("\n".join(sorted(problems)))
        print(f"\n{len(problems)} problem(s) across public/ ({pages} indexable pages checked)")
        sys.exit(1)
    print(f"{pages} indexable pages OK: GA4, pvuv, canonical, shared layout, JSON-LD, internal links")


if __name__ == "__main__":
    main()
