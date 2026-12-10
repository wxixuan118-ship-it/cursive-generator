# Cursive Text Generator

A static SEO-focused cursive font generator and cursive text generator website.

## Pages

- `/` targets `cursive font generator`
- `/` is the canonical `cursive text generator` page
- `/cursive-text-generator` and `/cursive-text-generator.html` redirect to `/`

## Deploy

This project is deployed as a static site with Anysites.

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
  (`.github/workflows/content-length.yml`). A push to `main` deploys immediately, so also
  enable the pre-push hook in each clone: `git config core.hooksPath .githooks`.
