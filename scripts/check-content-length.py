#!/usr/bin/env python3
"""Content-length gate: no indexable page under 650 words goes live.

Everything in public/ is served, so every public/**/*.html page that search engines
may index must have at least MIN_WORDS words of body copy. Words are counted the
same way as ~/.claude/skills/onpage-audit (the referee for scripts/new-page): the
first of <main>, <article>, [role=main], #content, .content, #main that holds
120+ words, else <body>; script/style/noscript/template/svg/iframe text is ignored.

Not checked (reported as skipped):
  - pages with <meta name="robots" content="noindex">
  - redirect stubs (<meta http-equiv="refresh">)
  - pages whose canonical points to a different URL
  - paths listed in scripts/content-length-exempt.txt (legal pages, verification files)

Usage (from the repo root):
  python3 scripts/check-content-length.py                 # all of public/
  python3 scripts/check-content-length.py FILE [FILE...]  # e.g. a draft before publishing
  python3 scripts/check-content-length.py --min 650 --verbose

Exit code 1 when any checked page is under the minimum. Standard library only.
"""
import argparse
import os
import re
import sys
from html.parser import HTMLParser

MIN_WORDS = 650
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, "public")
EXEMPT_FILE = os.path.join(ROOT, "scripts", "content-length-exempt.txt")

WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\-]*")
CJK = re.compile(r"[一-鿿぀-ヿ가-힯]")
SKIP_TEXT = {"script", "style", "noscript", "template", "svg", "iframe"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, attrs, [], parent


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root
        self.meta, self.canonical = [], None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "meta":
            self.meta.append(a)
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical = a.get("href", "")
        node = Node(tag, a, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.cur.tag == tag:
            self.cur = self.cur.parent

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def text_of(node):
    out = []

    def walk(n):
        for c in n.children:
            if isinstance(c, str):
                out.append(c)
            elif c.tag not in SKIP_TEXT:
                walk(c)
    walk(node)
    return " ".join(out)


def count_words(text):
    return len(WORD.findall(text)) + len(CJK.findall(text))


def find_all(node, pred):
    for c in node.children:
        if isinstance(c, Node):
            if pred(c):
                yield c
            yield from find_all(c, pred)


def main_region(root):
    selectors = [
        lambda n: n.tag == "main",
        lambda n: n.tag == "article",
        lambda n: n.attrs.get("role") == "main",
        lambda n: n.attrs.get("id") == "content",
        lambda n: "content" in n.attrs.get("class", "").split(),
        lambda n: n.attrs.get("id") == "main",
    ]
    for pred in selectors:
        first = next(find_all(root, pred), None)
        if first is not None and count_words(text_of(first)) >= 120:
            return first
    body = next(find_all(root, lambda n: n.tag == "body"), None)
    return body or root


def url_path(rel):
    """public-relative file path -> URL path it is served at."""
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def public_rel(path):
    """Path of a file relative to the public/ folder it lives in (works for drafts too)."""
    p = os.path.abspath(path).replace(os.sep, "/")
    i = p.rfind("/public/")
    return p[i + len("/public/"):] if i >= 0 else os.path.basename(p)


def load_exempt():
    out = {}
    if os.path.exists(EXEMPT_FILE):
        for line in open(EXEMPT_FILE, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            path, _, why = line.partition("#")
            out[path.strip()] = why.strip() or "listed in content-length-exempt.txt"
    return out


def check(path, exempt):
    rel = public_rel(path)
    if rel in exempt:
        return "skip", None, "exempt: " + exempt[rel]
    t = Tree()
    t.feed(open(path, encoding="utf-8", errors="replace").read())
    for m in t.meta:
        if m.get("name", "").lower() == "robots" and "noindex" in m.get("content", "").lower():
            return "skip", None, "noindex"
        if m.get("http-equiv", "").lower() == "refresh":
            return "skip", None, "redirect stub (meta refresh)"
    if t.canonical and "/public/" in os.path.abspath(path).replace(os.sep, "/"):
        canon = re.sub(r"^https?://[^/]+", "", t.canonical.strip()) or "/"
        if canon.split("#")[0].split("?")[0] != url_path(rel):
            return "skip", None, "canonical points to " + canon
    words = count_words(text_of(main_region(t.root)))
    return ("ok" if words >= MIN else "fail"), words, ""


def main():
    global MIN
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*", help="HTML files to check (default: all of public/)")
    ap.add_argument("--min", type=int, default=MIN_WORDS)
    ap.add_argument("--verbose", action="store_true", help="also list passing and skipped pages")
    args = ap.parse_args()
    MIN = args.min
    files = args.files or sorted(
        os.path.join(dp, f) for dp, dn, fn in os.walk(PUBLIC) for f in fn if f.endswith(".html"))
    exempt = load_exempt()
    fails, passed, skipped = [], [], []
    for f in files:
        state, words, why = check(f, exempt)
        row = (words, url_path(public_rel(f)), why)
        (fails if state == "fail" else passed if state == "ok" else skipped).append(row)
    if args.verbose:
        for w, u, _ in sorted(passed):
            print(f"  ok   {w:>5}  {u}")
        for _, u, why in sorted(skipped, key=lambda r: r[1]):
            print(f"  skip        {u}  ({why})")
    for w, u, _ in sorted(fails):
        print(f"  FAIL {w:>5}  {u}")
    print(f"content-length: {len(passed)} ok, {len(fails)} under {MIN} words, {len(skipped)} skipped")
    if fails:
        print(f"Pages under {MIN} words must not go live. Expand them, move them out of public/ "
              f"(e.g. to drafts/), or noindex them if they are not meant for search.")
    return 1 if fails else 0


MIN = MIN_WORDS
if __name__ == "__main__":
    sys.exit(main())
