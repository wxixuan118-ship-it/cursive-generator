# Cursive Text Generator

A static SEO-focused cursive font generator and cursive text generator website.

## Architecture

`public/` is the only site tree: edit pages there, every build script writes there, and only it is
served. The site runs as an nginx container on Anysites (`Dockerfile` + `nginx.conf`, like
fishcareai.com); redirects live in `redirects/redirects.csv` and are generated into `nginx.conf`. The full rules — URL
conventions, shared layout, navigation, downloads, caching — are in `docs/architecture.md`.

Before pushing (the pre-push hook runs all three):

```bash
python3 scripts/check-content-length.py   # no indexable page under 650 words
python3 scripts/check-pages.py            # GA4, canonical, layout, internal links, sitemaps
python3 scripts/redirects.py check        # redirect table
```

## Pages

- `/` is the canonical `cursive text generator` page
- `/cursive-text-generator`, `/cursive-text-generator/` and `/cursive-text-generator.html` redirect to `/`

## Deploy

Anysites builds `Dockerfile` (nginx:alpine serving `public/` with `nginx.conf`) on every push to `main`.

Production domain configured in metadata:

```text
https://cursive-text-generator.net
```

## Content-length rule

No indexable page goes live with fewer than **650 words** of body copy. Everything in
`public/` is served, so the rule applies to every `public/**/*.html` page that is not
`noindex`, not a redirect stub, and not canonicalised elsewhere.

```bash
python3 scripts/check-content-length.py            # whole site
python3 scripts/check-content-length.py FILE.html  # one page or a draft, before publishing
```

- Words are counted like `onpage-audit`: the first `<main>`/`<article>` region with 120+
  words, ignoring scripts, styles and SVG.
- `scripts/content-length-exempt.txt` lists the only exceptions: legal/trust pages and
  search-engine verification files. Content pages are never added there.
- A page that is not ready stays in `drafts/` (not served) until it passes.
- CI runs the check on every push and pull request touching `public/`
  (`.github/workflows/site-checks.yml`). A push to `main` deploys immediately, so also
  enable the pre-push hook in each clone: `git config core.hooksPath .githooks`.
