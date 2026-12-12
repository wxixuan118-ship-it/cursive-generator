// The shared layout layer. public/ is the only site tree, so this walks public/
// and makes every indexable page carry the same chrome, without touching copy:
//   1. GA4 (G-L34V5ZL59H) and pvuv.ai (gUFWPdL2) in <head>; pvuv also goes on
//      noindex pages and 404.html, but not on redirect stubs
//   2. the AdSense loader in <head>
//   3. footer bottom-bar links About / Contact / Privacy Policy / Terms
//      (static HTML, so they do not depend on navigation.js running)
//   4. the current navigation.js cache-buster (the header, sub-nav, mobile
//      drawer and footer columns are all rendered by /assets/navigation.js)
// Pages built by any scripts/build-*.mjs generator run through this afterwards,
// so a generator never has to know about analytics or ads.
// Safe to re-run; it only rewrites files that change. Run from the repo root:
//   node scripts/ensure-site-chrome.mjs
//   node scripts/ensure-site-chrome.mjs --nav-version 20261211   # bump nav cache-buster
//   node scripts/ensure-site-chrome.mjs --check                  # list pages that need a fix, write nothing
import fs from 'node:fs';
import path from 'node:path';

const repo = process.cwd();
const site = path.join(repo, 'public');
const argv = process.argv.slice(2);
const CHECK = argv.includes('--check');
const navArg = argv.includes('--nav-version') ? argv[argv.indexOf('--nav-version') + 1] : null;
const NAV_VERSION = navArg
  || (fs.readFileSync(path.join(site, 'index.html'), 'utf8').match(/navigation\.js\?v=([0-9a-z]+)/) || [, '20260915'])[1];

const GA_ID = 'G-L34V5ZL59H';
const GA_TAG = `<script async src="https://www.googletagmanager.com/gtag/js?id=${GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','${GA_ID}');</script>`;
const PVUV_ID = 'gUFWPdL2';
const PVUV_TAG = `<script defer src="https://www.pvuv.ai/f.js"
        data-site="${PVUV_ID}"
        data-api="https://in.pvuv.ai"></script>`;
const ADS_TAG = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6697313643773879" crossorigin="anonymous"></script>';
// Add ['/blog/', 'Blog'] back once public/blog/index.html exists.
const LEGAL = [
  ['/about.html', 'About'],
  ['/contact.html', 'Contact'],
  ['/privacy.html', 'Privacy Policy'],
  ['/terms.html', 'Terms'],
];
const SKIP_DIRS = new Set(['assets', 'extension', 'fonts']);
const SKIP_FILES = /^(startupranking|yandex_|google)/;

function* walk(dir) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    if (ent.isDirectory()) {
      if (SKIP_DIRS.has(ent.name)) continue;
      yield* walk(path.join(dir, ent.name));
    } else if (ent.name.endsWith('.html') && !SKIP_FILES.test(ent.name)) {
      yield path.join(dir, ent.name);
    }
  }
}

const isStub = (html) => /http-equiv="refresh"/i.test(html); // a leftover redirect stub, not a page
const isNoindex = (html) => /<meta[^>]+name="robots"[^>]*noindex/i.test(html);
const hrefKey = (h) => h.replace(/^\//, '');

function insertBeforeHeadEnd(html, tag) {
  const i = html.indexOf('</head>');
  if (i < 0) return null;
  return html.slice(0, i) + tag + '\n' + html.slice(i);
}

function fixGa(html) {
  if (html.includes(GA_ID)) return { html, changed: false };
  const next = insertBeforeHeadEnd(html, GA_TAG);
  return next ? { html: next, changed: true, what: 'ga4' } : { html, changed: false };
}

function fixPvuv(html) {
  if (html.includes(PVUV_ID)) return { html, changed: false };
  const next = insertBeforeHeadEnd(html, PVUV_TAG);
  return next ? { html: next, changed: true, what: 'pvuv' } : { html, changed: false };
}

function fixAds(html) {
  if (html.includes('adsbygoogle.js')) return { html, changed: false };
  const next = insertBeforeHeadEnd(html, ADS_TAG);
  return next ? { html: next, changed: true, what: 'adsense' } : { html, changed: false };
}

function fixFooterLinks(html) {
  const m = html.match(/<span class="footer-links">([\s\S]*?)<\/span>/);
  if (!m) return { html, changed: false };
  const inner = m[1];
  const anchors = [...inner.matchAll(/<a [^>]*href="([^"]+)"[^>]*>[\s\S]*?<\/a>/g)];
  const have = new Map(anchors.map((a) => [hrefKey(a[1]), a[0]]));
  const missing = LEGAL.some(([h, label]) => have.get(hrefKey(h)) !== `<a href="${h}">${label}</a>`);
  if (!missing) return { html, changed: false };
  const legalKeys = new Set(LEGAL.map(([h]) => hrefKey(h)));
  const rest = anchors.filter((a) => !legalKeys.has(hrefKey(a[1]))).map((a) => a[0]);
  const legal = LEGAL.map(([h, label]) => `<a href="${h}">${label}</a>`);
  const multiline = inner.includes('\n');
  const rebuilt = multiline
    ? `\n        ${[...legal, ...rest].join('\n        ')}\n      `
    : [...legal, ...rest].join('');
  return { html: html.replace(m[0], `<span class="footer-links">${rebuilt}</span>`), changed: true, what: 'footer' };
}

function fixNavVersion(html) {
  const next = html.replace(/navigation\.js\?v=[0-9a-z]+/g, `navigation.js?v=${NAV_VERSION}`);
  return { html: next, changed: next !== html, what: 'nav-version' };
}

let touched = 0;
for (const file of walk(site)) {
  const original = fs.readFileSync(file, 'utf8');
  if (isStub(original)) continue;
  const fixes = isNoindex(original) || path.basename(file) === '404.html'
    ? [fixPvuv]
    : [fixGa, fixPvuv, fixAds, fixFooterLinks, fixNavVersion];
  let html = original;
  const what = [];
  for (const fix of fixes) {
    const r = fix(html);
    html = r.html;
    if (r.changed) what.push(r.what);
  }
  if (!what.length) continue;
  touched++;
  const rel = path.relative(site, file);
  console.log(`${CHECK ? 'needs' : 'updated'} ${rel} (${what.join(', ')})`);
  if (!CHECK) fs.writeFileSync(file, html);
}
console.log(`${touched} file(s) ${CHECK ? 'need the shared chrome' : 'updated'}`);
if (CHECK && touched) process.exit(1);
