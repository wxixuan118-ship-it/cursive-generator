# Site architecture

Rules for how cursive-text-generator.net is built and served. Set 2026-12-11 (items 1–7 of the
architecture review in `docs/seo-audit-90-day-plan.md`). The checks named below run in the
pre-push hook (`git config core.hooksPath .githooks`) and in CI (`.github/workflows/site-checks.yml`).

## 1. One source tree: `public/`

- `public/` is the site. A push to `main` deploys it and nothing else is served.
- Edit pages in `public/` directly. Every `scripts/build-*` generator, `scripts/new-page/*`,
  `build-blog.mjs`, `build-nation-pages.py`, the letter scripts and `build-font.py` read and
  write `public/` only. There is no root copy and no mirror step any more.
- Not served, kept in the repo: `scripts/`, `docs/`, `redirects/`, `font-source/`, `font-release/`, `drafts/`.
- `drafts/unpublished-root-2026-12/` holds the 76 pages and files that only ever existed in the
  old root copy (tattoo, username and font pages retired on 2026-09-21, the two `/free-fonts/`
  pages, 4 showcase images). They are not live. To launch one, move it into `public/` and pass
  the new-page gate in the 90-day plan.
- `drafts/retired-2026-12-11/` holds `cursive-text-generator.html`, now a 301 to `/`.

## 2. Redirects: one table, served by nginx

> **Status 2026-12-11:** the original Anysites project is static and ignores the `Dockerfile`.
> A second Anysites project of type DOCKER (`cursive-text-generator-08c874.anysites.app`) builds
> this repo's `Dockerfile`; there all 232 redirects, the 404 page, gzip and cache headers check out.
> Until `www.cursive-text-generator.net` is moved to that project, live 301s still come from the
> Cloudflare list `ctg_redirects`, and four meta-refresh fallback stubs in `public/` answer
> `/cursive-letters/`, `/cursive-text-generator/`, `/cursive-text-generator.html` and
> `/chrome-extension/` on the static project (the Dockerfile deletes them from the nginx image).
> Cutover steps: `docs/TODO.md`.

- The site runs as an nginx container on Anysites, the same setup as fishcareai.com:
  `Dockerfile` (nginx:alpine) copies `public/` into the image and `nginx.conf` into nginx.
  `.dockerignore` keeps everything except `public/` and `nginx.conf` out of the build.
- Every redirect is a row in `redirects/redirects.csv` (`source,target,status`).
  `python3 scripts/redirects.py nginx` writes them into the generated block of `nginx.conf`
  as `location = /old { return 301 /new; }`. A redirect goes live with the push that adds it;
  there is no dashboard step.
- `<dir>/index.html` → `<dir>/` is one server-level rule in `nginx.conf` (a location rule would
  loop on nginx's own index lookup). Apex → www is in `nginx.conf` too, behind Cloudflare's rule.
- `python3 scripts/redirects.py check` (pre-push, CI): every target is a real page in
  `public/`, no chains, no row hides a live page, and `nginx.conf` matches the CSV.
- `python3 scripts/redirects.py live [BASE]`: requests every source and expects one hop to the
  target, which must return 200. Run it after each deploy, or against a local container:
  `docker build -t ctg . && docker run -p 3999:3000 ctg`, then `live http://localhost:3999`.
- The old Cloudflare Bulk Redirect list `ctg_redirects` runs before nginx. Once nginx serves
  everything, turn that Bulk Redirect rule off so there is one source of redirects
  (otherwise its stale rows win and some URLs take two hops).
- Retiring a page: move the file out of `public/`, add a 301 row to the closest live page,
  run `redirects.py nginx`, remove the URL from `sitemap.xml`, `sitemap.html`,
  `indexnow-urls.txt` and any internal link, all in one commit. No retired URL is left as a
  404. Pages that were never crawled and were retired before 2026-12
  (`scripts/retired-pages.txt`) stay 404.

## 3. URL conventions

| Kind | Pattern | Examples |
| --- | --- | --- |
| Existing tool and content pages | flat `.html`, never renamed (URL freeze to 2027-03-10) | `/cursive-font-generator.html`, `/cursive-letters-a-z.html` |
| New content clusters | directory, trailing slash, lowercase, hyphens | `/cursive-letters/b-in-cursive/`, `/words/love-in-cursive/`, `/cursive-numbers/` |
| Cluster hub | the cluster directory itself, or the existing `.html` hub when one exists | `/cursive-letters-a-z.html` is the letters hub; `/cursive-letters/` redirects to it |
| Blog | `/blog/<slug>/` | `/blog/cursive-alphabet-chart/` (`/blog/` is a 302 to `/` until the index page passes the 650-word gate) |
| Worksheet landing pages | `/worksheets/<slug>/` | `/worksheets/cursive-b/` |
| Downloadable files | `/downloads/<kind>/<slug>.<ext>`, never renamed once linked | `/downloads/worksheets/cursive-b.pdf`, `/downloads/alphabet-charts/cursive-alphabet-uppercase.pdf` |
| Font files | `/assets/fonts/<font>/` (already submitted to font directories) | `/assets/fonts/ctg-everly-script/CTGEverlyScript.zip` |
| Font pages | `/free-fonts/<font>.html` (the address in the font-directory submission kit) | `/free-fonts/ctg-everly-script.html` |

- Canonical host is `https://www.cursive-text-generator.net`. Every indexable page has a
  self-referencing canonical; `check-pages.py` enforces it.
- Never create both `x.html` and `x/` for the same page. One URL per page; the other form is
  a redirect row.

## 4. Shared layout and page checks

- Header, sub-nav, mobile drawer and footer columns are rendered by `/assets/navigation.js`
  into `<header class="site-header">`, `#nav-drawer` and `<footer class="site-footer">`.
  Pages only ship those empty shells plus the footer bottom bar.
- `node scripts/ensure-site-chrome.mjs` is the shared layout pass. It adds GA4 (`G-L34V5ZL59H`),
  pvuv.ai (`gUFWPdL2`, also on noindex pages and 404),
  the AdSense loader and the footer legal links to any indexable page missing them, and rolls
  the `navigation.js?v=` cache-buster. Run it after any generator, and with
  `--nav-version YYYYMMDD` after editing `navigation.js`.
- `python3 scripts/check-pages.py` (pre-push, CI) fails on: missing GA4, pvuv, canonical, header,
  footer, `navigation.js` or JSON-LD; any internal link (page or `navigation.js`) that 404s or
  hits a redirect; meta-refresh stubs in `public/`; `sitemap.xml` or `indexnow-urls.txt`
  entries that 404 or redirect.
- `python3 scripts/check-content-length.py`: no indexable page under 650 words.

## 5. Navigation: two audiences

- Top bar, left group (Unicode font tools): Generator, Fonts, Styles, Themes.
- Top bar, right group after a divider (learning handwritten cursive): Letters
  (`/cursive-letters-a-z.html`), Worksheets (`/printable-cursive-handwriting-practice-sheets.html`).
- Hubs: letters → `/cursive-letters-a-z.html` (links all 26 letter pages); worksheets → the
  printable sheets page; blog → posts listed in `navigation.js` until `/blog/` exists.
  New clusters (`/words/`, `/cursive-numbers/`, `/worksheets/`) get a hub and an entry in the
  matching `navigation.js` section when their first page launches.
- The homepage footer badge carousel stays as it is.

## 6. Downloads

- Worksheets and charts go in `public/downloads/`, laid out as in the URL table. Each file is
  linked from a page that explains it (the letter page for a single-letter sheet, the chart post
  for the alphabet charts); never link a bare file from the nav.
- File names are permanent once published, because outreach and Pinterest pins point at them.
  Replace content in place; to retire a file, add a redirect row like any page.
- Cache: `/downloads/*` and `/assets/fonts/*` follow the static-asset rule below.

## 7. Caching and errors

Origin headers come from `nginx.conf`:

| What | Cache-Control |
| --- | --- |
| CSS/JS with `?v=` | `public, max-age=31536000, immutable` |
| CSS/JS without `?v=` | `public, max-age=86400` |
| Images, fonts, PDF, ZIP | `public, max-age=604800` |
| HTML | `public, max-age=300, stale-while-revalidate=600` |

- nginx also gzips text responses and serves `public/404.html` (noindex, tool search seeded
  from the missing URL) with a real 404 status for every unknown path.
- Cloudflare does not store HTML by default (`cf-cache-status: DYNAMIC`). To serve HTML from
  the edge, add one Cache Rule: hostname is www and the path ends with `.html` or `/` →
  Eligible for cache, Edge TTL "use origin cache-control" or 1 day. With a long edge TTL,
  purge after deploys: `.github/workflows/purge-cache.yml` does it when the
  `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ZONE_ID` repository secrets exist.
- Check after deploy: `curl -sI https://www.cursive-text-generator.net/does-not-exist` returns
  404 with the branded page; `curl -sI .../assets/styles.css?v=20260913` shows the 1-year header.
