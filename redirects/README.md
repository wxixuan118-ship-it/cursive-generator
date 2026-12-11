# Redirects

`redirects.csv` is the single source of truth for every redirect on the site
(`source,target,status`). nginx serves them: the block between `BEGIN/END GENERATED REDIRECTS`
in `../nginx.conf` is generated from this file (same setup as fishcareai.com).

## After changing `redirects.csv`

```bash
python3 scripts/redirects.py nginx    # regenerate the block in nginx.conf
python3 scripts/redirects.py check    # targets are real pages, no chains, nginx.conf in sync
```

Commit the CSV and `nginx.conf` together; the push deploys them. Then:

```bash
python3 scripts/redirects.py live     # every source: one hop to its target, target 200
```

To test before pushing: `docker build -t ctg . && docker run --rm -p 3999:3000 ctg`, then
`python3 scripts/redirects.py live http://localhost:3999`.

## Cloudflare

The old Bulk Redirect list `ctg_redirects` still runs in front of nginx. When nginx is live,
turn its Bulk Redirect rule off (Rules → Bulk Redirects) so stale rows there stop adding hops.
`python3 scripts/redirects.py cloudflare` can still export the table in that list's format.

## History

- 2026-12-11: rebuilt from the live site, the Sep 28 Cloudflare CSV and the old
  `public/_redirects`. Fixed rows whose target was a 404 (`/copy-and-paste/`,
  `/cursive-name-generator.html`), added the 404 URLs from appendix B of
  `docs/seo-audit-90-day-plan.md`, turned 65 meta-refresh pages into real 301s, retired
  `/cursive-text-generator.html` into `/`, and moved serving from Cloudflare to nginx.
