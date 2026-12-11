#!/usr/bin/env python3
"""The one place redirects are defined: redirects/redirects.csv.

The host (Anysites) ignores _redirects, Caddyfile and meta-refresh is not a real
redirect, so every redirect lives in the Cloudflare Bulk Redirect list
`ctg_redirects`. This script keeps that list honest.

  python3 scripts/redirects.py check        # offline: every target is a real page, no chains,
                                            # no source shadows a live page (runs in pre-push / CI)
  python3 scripts/redirects.py cloudflare   # write redirects/cloudflare-bulk-redirects.csv for
                                            # Cloudflare > Bulk Redirects > ctg_redirects > import
  python3 scripts/redirects.py live         # request every source on the live site: one 301 hop
                                            # to the target, target returns 200

Columns of redirects/redirects.csv: source,target,status (301 permanent, 302 temporary).
To retire a page: move it out of public/, add one row here pointing at the closest
live page, run `check`, regenerate the Cloudflare CSV and import it in the same change.
"""
import csv
import os
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(ROOT, "public")
TABLE = os.path.join(ROOT, "redirects", "redirects.csv")
CF_OUT = os.path.join(ROOT, "redirects", "cloudflare-bulk-redirects.csv")
HOST = "www.cursive-text-generator.net"


def load():
    with open(TABLE, newline="", encoding="utf-8") as f:
        return [(r["source"], r["target"], r["status"]) for r in csv.DictReader(f)]


def served_file(url_path):
    """public/ file that answers url_path, or None."""
    p = url_path.split("#")[0].split("?")[0]
    rel = p.lstrip("/")
    cands = [os.path.join(SITE_DIR, rel, "index.html")] if (p.endswith("/") or rel == "") else [os.path.join(SITE_DIR, rel)]
    for c in cands:
        if os.path.isfile(c):
            return c
    return None


def is_stub(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return 'http-equiv="refresh"' in f.read(4000).lower()


def check(rows):
    problems = []
    sources = {}
    for s, t, st in rows:
        if not s.startswith("/") or not t.startswith("/"):
            problems.append(f"{s}: source and target must be site paths")
        if st not in ("301", "302"):
            problems.append(f"{s}: status {st} (use 301 or 302)")
        if s in sources:
            problems.append(f"{s}: listed twice")
        sources[s] = t
    for s, t, _ in rows:
        if t in sources:
            problems.append(f"{s} -> {t}: chain, {t} redirects again to {sources[t]}")
        f = served_file(t)
        if not f:
            problems.append(f"{s} -> {t}: target is not a file in public/")
        elif is_stub(f):
            problems.append(f"{s} -> {t}: target is a meta-refresh stub, not a page")
        live = served_file(s)
        canonicalising = s.endswith("/index.html") and t == s[: -len("index.html")]
        if live and not is_stub(live) and not canonicalising:
            problems.append(f"{s}: shadows a real page in public/ ({os.path.relpath(live, ROOT)}); remove the row or the page")
    return problems


def cloudflare(rows):
    # Cloudflare list import: no header; source, target, status, preserve query string,
    # include subdomains, subpath matching, preserve path suffix.
    with open(CF_OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        for s, t, st in rows:
            w.writerow([f"{HOST}{s}", f"https://{HOST}{t}", st, "TRUE", "FALSE", "FALSE", "FALSE"])
    print(f"wrote {os.path.relpath(CF_OUT, ROOT)} ({len(rows)} rows)")


class NoFollow(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url):
    opener = urllib.request.build_opener(NoFollow)
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "ctg-redirect-check"})
    try:
        r = opener.open(req, timeout=60)
        return r.status, None
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location")
    except Exception as e:  # network trouble: report, don't crash
        return 0, str(e)


def live(rows):
    def one(row):
        s, t, st = row
        code, loc = fetch(f"https://{HOST}{s}")
        want = f"https://{HOST}{t}"
        if code != int(st) or (loc or "").split("?")[0] not in (want, t):
            return f"{s}: got {code} -> {loc}, want {st} -> {t}"
        code2, _ = fetch(want)
        if code2 != 200:
            return f"{s} -> {t}: target returns {code2}"
        return None
    with ThreadPoolExecutor(12) as ex:
        return [p for p in ex.map(one, rows) if p]


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    rows = load()
    if cmd == "cloudflare":
        problems = check(rows)
        if problems:
            print("\n".join(problems)); sys.exit(1)
        cloudflare(rows)
        return
    problems = check(rows) if cmd == "check" else live(rows) if cmd == "live" else [f"unknown command {cmd}"]
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} redirect problem(s) in {os.path.relpath(TABLE, ROOT)}")
        sys.exit(1)
    print(f"{len(rows)} redirects OK ({cmd})")


if __name__ == "__main__":
    main()
