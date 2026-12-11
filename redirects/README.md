# Redirects

`redirects.csv` is the single source of truth for every redirect on the site
(`source,target,status`). Cloudflare serves them from the Bulk Redirect list `ctg_redirects`;
the host ignores `_redirects` files.

## After changing `redirects.csv`

```bash
python3 scripts/redirects.py check        # targets are real pages, no chains
python3 scripts/redirects.py cloudflare   # writes cloudflare-bulk-redirects.csv
```

Then in Cloudflare: **Manage Account → Configurations → Lists → `ctg_redirects`**.

- To replace the whole list (simplest, no duplicates): select all items → Remove, then
  **Add items → Upload CSV** with `cloudflare-bulk-redirects.csv` → Add. The Bulk Redirect
  rule that uses the list keeps working; it picks up the new items at once.
- Check: `python3 scripts/redirects.py live` must print `... redirects OK (live)`.

The CSV has no header. Columns: source URL (host + path), target URL, status, preserve query
string, include subdomains, subpath matching, preserve path suffix.

## History

- 2026-12-11: rebuilt from the live site and the old `public/_redirects`. Fixed 10 rows whose
  target was a 404 (`/copy-and-paste/`, `/cursive-name-generator.html`), added the 404 URLs from
  appendix B of `docs/seo-audit-90-day-plan.md`, turned the meta-refresh pages
  (`/cursive-letters/`, `/cursive-text-generator/`, `/chrome-extension/` and 62 others) into
  real 301s, and retired `/cursive-text-generator.html` into `/`.
  The older `cloudflare-bulk-redirects.csv` outside the repo (in the iCloud project folder) is
  superseded by this folder.
