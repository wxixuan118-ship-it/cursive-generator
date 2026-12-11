# SEO 审计与 90 天计划

审计日期 2026-12-10，计划周期 2026-12-10 → 2027-03-10。站点：`www.cursive-text-generator.net`（2026-08-20 上线，约 3.7 个月）。

## 结论

1. **技术底子没问题，问题不在 on-page 打分。** HTTPS 和 www 跳转都是一跳到位，sitemap 里 87 个 URL 全部 200 且 canonical 指向自己，没有重复的 title 和 description，每页一个 H1。10 月 22 日的页面审计里多数页面 on-page 分数已在 95 以上。
2. **最大的问题是站点一直没稳定下来。** 3 个多月里页面反复上线、下线、改标题；20 个下线的 URL 直接返回 404；12 月 9 日上线的 11 个页面每页只有 40–70 个词。
3. **最大的机会是单个字母的关键词。** 你的关键词表里，"cursive b" 这类词合计约 22 万月搜索量，KD 19–30。26 个字母页已全部在线，但页面首屏给的是可复制的 Unicode 字符，而搜这些词的人要的是手写写法和练习纸。
4. **核心词 "cursive text generator" 90 天内进不了首页。** 抽查的搜索结果里是 Namecheap、Picsart、Kapwing、Fotor、Creative Fabrica 这类大站。90 天应该用在字母、单词、练习纸这些低难度词上。
5. **这次审计没有拿到 Search Console 和流量数据**，第 1 周要先补上，后面的目标数字才能定。

## 依据和缺口

| 来源 | 情况 |
| --- | --- |
| 线上抓取 | `public/` 下全部 165 个 HTML 文件逐个请求：103 个返回 200，62 个 301。其中可索引的内容页 93 个。 |
| 仓库历史 | GitHub 全部分支的提交记录（上线、下线、改标题的时间线）。 |
| 你的研究文件 | `cursive_keywords_KD10-30_volume1000plus.xlsx`（搜索量和 KD）、`站点页面审计-2026-10-22.csv`、竞品外链分析、外链合并总表、Cloudflare 跳转 CSV。 |
| 搜索结果抽查 | 5 个查询，用的是网页搜索工具，不是 Google 美国区的实时结果，只能当参考。 |
| **缺：Search Console** | 这次会话里没有 `MATON_API_KEY`，内置浏览器也没登录 Google。所以没有索引数、展示、点击、排名数据。 |
| **缺：流量统计** | 这个项目里连接的 pvuv 统计是 `describetheimage.com` 的，不是本站。本站用的是 GA4（`G-L34V5ZL59H`），这次没有读取权限。 |
| 页面速度 | 只在我这边的网络上用浏览器测了两页，不能代表美国用户，结论仅供排查方向。 |

## 审计发现（按影响排序）

### 1. URL 和标题不稳定

- 9-21 下线 104 个页面，9-22 合并一批，9-30 重新上线 12 个，10-03 重新上线 6 个用户名页，10-09 又下线 9 个，10-22 下线 16 个，11-17 恢复 `cursive-text-generator.html`，12-09 又把它的内链全部去掉。
- 首页 title 自 10 月 11 日以来至少换了 3 版，目标词在 "cursive generator" 和 "cursive text generator" 之间来回切换。搜索结果里首页标题显示的还是旧的 "Cursive Generator"。
- 新域名每改一次 URL 或标题，搜索引擎就要重新评估一次。页面上线不到 2 个月就因为"没被索引"下线，时间太短。

### 2. 下线的页面返回 404，还有 301 指向 404

- 20 个下线 URL 现在是 404，包括 `/cursive-name-generator.html`、`/cursive-practice-sheets.html`、`/copy-and-paste/`、`/blog/` 和 14 篇博客。完整清单和建议去向见附录 B。
- `/copy-and-paste/` 和 `/blog/cursive-text-platform-guide/` 在搜索结果抽查里仍然出现，说明它们被索引过。
- 线上确认有 8 条 301 的终点是 404（6 条到 `/copy-and-paste/`，2 条到 `/cursive-name-generator.html`）。本地 Cloudflare CSV 里指向这 4 个 404 页面的共 27 行。
- 本地 CSV 和 Cloudflare 后台不一致：CSV 里有 `/cursive-text-generator.html → /`，线上这个 URL 却是 200。

### 3. 12 月 9 日上线的薄页面

- 11 个页面正文只有 38–67 个词：`/cursive-numbers-generator.html`、`/wedding-cursive-font-generator.html`、`/cursive-font-for-instagram-tiktok.html`、`/words/` 和 7 个单词页。`/cursive-letters/` 总览页 173 词。清单见附录 C。
- 这 12 个页面没有站点头部和页脚，没有结构化数据，没有 GA 和 AdSense 代码，每页只有 1 个内链。
- 它们已在 sitemap 里，昨天也提交了 IndexNow。新站出现一批几乎没有内容的页面，容易拉低整站的质量评估。
- **已处理（12-10，`ee0a768`）：** 前 11 个页面已撤下，源文件移到 `drafts/thin-pages-2026-12/`，线上返回 404。它们只上线了一天，没有外链和排名，所以不做 301。已从 sitemap 和 IndexNow 列表移除，并通知 IndexNow 重新抓取。`/cursive-letters/` 仍待处理。

### 4. 字母页和搜索意图不匹配

- 字母页现状：约 1,240 词，1 张图，有笔顺、易混字母、FAQ 等小节，内容本身不差。
- 首屏是可复制的 Unicode 字符表，title 是 `B in Cursive — Why b Gets Mistaken for v | Copy & Paste`。
- 抽查 "cursive b" 的结果，排前面的是 education.com、Twinkl、Super Teacher Worksheets、ReadingVine 这类练习纸和写法教程。
- 每个字母没有自己的可下载练习纸，只链到整张字母表练习纸。有 FAQ 小节但没有 FAQPage 结构化数据。

### 5. 同一个关键词有多个页面

| 关键词意图 | 相互竞争的页面 | 建议 |
| --- | --- | --- |
| cursive text generator | `/`（H1 就是这个词）和 `/cursive-text-generator.html`（1,643 词，可索引，已无内链） | 后者 301 到 `/` |
| 字母总览 | `/cursive-letters/`（173 词，无布局）和 `/cursive-letters-a-z.html`（1,008 词，53 个页面链入） | 前者 301 到后者 |
| Instagram 字体 | `/cursive-font-for-instagram-tiktok.html`（42 词）、`/instagram-font-generator.html`、`/blog/cursive-text-instagram/` | 第一个已于 12-10 撤下，不再单独上线 |
| cursive tattoo font | `/cursive-tattoo-font.html`（已上线）和同名博客草稿 | 草稿换角度，写 "cursive handwriting for tattoos" |

### 6. 内链

- `/blog/cursive-alphabet-chart/` 没有任何内链。它的目标词 "cursive alphabet chart" 是表里最容易的高量词（6,600，KD 15）。
- `/blog/cursive-text-instagram/` 只有 2 个内链，`/cursive-tattoo-font.html` 只有 1 个。
- 24 个页面链接到 `/cursive-fonts.html`，它会 301 到 `/cursive-font-generator.html`。另有 5 个被内链的 URL 也是 301。

### 7. 统计代码不全

- 93 个可索引页面里有 36 个没有 GA4 代码：全部文字样式页（bold、italic、bubble 等）、国家页、`/instagram-font-generator.html` 和 12 月 9 日的新页面。这些页面的流量现在看不到。

### 8. 外链

- 现有外链基本是工具目录和徽章互换。外链总表里 256 个目录，约 57 个已提交或待审核，记录了收录页的只有 5 个。这类链接权重低。
- 没有内容型外链。站点有三样别人愿意链接的东西还没用起来：两款自有 OFL 字体（CTG Everly Script、CTG Signature Script）、可打印练习纸、Chrome 扩展。
- 首页页脚的目录徽章保留不动。

### 9. 技术小项

| 项 | 现状 | 处理 |
| --- | --- | --- |
| 404 页面 | 返回 404 但正文是空的 | 做一个带搜索入口和热门工具链接的 404 页 |
| `/_redirects`、`/_headers` | 作为纯文本公开可访问，主机不读它们 | 从 `public/` 删除 |
| 占位页 | `/cursive-text-generator/`、`/chrome-extension/` 是 200 加 noindex | 改成 301 |
| 字体样张页、扩展弹窗页 | `/assets/fonts/*/specimen.html`、`/extension/popup.html` 可索引 | 加 noindex |
| HTML 缓存 | `cf-cache-status: DYNAMIC`，没有 cache-control；我这边测到首字节 0.5–2.7 秒 | 在 Cloudflare 加 HTML 缓存规则 |
| 静态资源缓存 | 只有 4 小时，文件名已带 `?v=` 版本号 | 改为 1 年 |
| og:image | 17 页缺失；19 页共用一张 1.9 MB 的 PNG | 补齐，压到 300 KB 以内 |
| title 长度 | 5 个超过 60 字符 | 顺手缩短 |
| 移动端速度 | 我这边测首页 LCP 约 10 秒、字母页约 4.7 秒，LCP 元素是加载完成后才出现的文字 | 用 PageSpeed Insights 在美国节点复测后再决定 |

## 策略

1. **先稳定，再扩张。** 第 1–3 周把该改的一次改完，之后冻结。
2. **主攻手写草书的长尾词。** 顺序是字母 → 练习纸和字母表 → 单词 → 数字和大写。核心词靠这些页面积累的权重慢慢带。
3. **用可下载的东西换外链。** 字体和练习纸比目录提交更能拿到真实链接。

**冻结规则（到 2027-03-10）**

- 首页、字母页、练习纸页、签名页、`cursive-font-generator.html` 的 URL、title、H1，除本计划第 1–3 周列出的一次性修改外不再改。
- 页面下线前必须同时满足：上线满 90 天、Search Console 里没有展示、没有外链。
- 下线一律 301 到最接近的页面，同一次提交里更新 Cloudflare 列表、sitemap 和内链。不再出现 404。

**新页面上线门槛**

- 用共享布局（头部、页脚、GA4、结构化数据）。
- 正文不少于 650 词，且不是套模板换词。这是硬门槛：`scripts/check-content-length.py`（12-10 起在 CI 和 pre-push hook 里执行）。
- 至少 1 张原创图。
- `onpage-audit` 不低于 95 分。
- 至少 3 个正文内链指向它。
- 每周新 URL 不超过 10 个。

## 90 天计划

### 第 1 周（12-10 → 12-16）：补数据，止血

- [ ] 从 Search Console 导出近 3 个月的 Performance（按 query 和 page）和 Pages 索引报告，放到 `docs/gsc/`。记录基线：已索引页数、总展示、总点击、有展示的页面数。
- [x] 给缺 GA4 的页面补上代码（12-11，`scripts/ensure-site-chrome.mjs` 统一注入，`scripts/check-pages.py` 在 pre-push 和 CI 里把关，见 `docs/architecture.md`）。
- [ ] 把附录 B 的 301 加进 Cloudflare 列表 `ctg_redirects`，并把指向 404 的旧行改成直达最终页面。12-11 已整理成 `redirects/redirects.csv`（232 行，无链、无 404 终点），按 fishcareai.com 的做法生成到 `nginx.conf`，随部署生效；上线后跑 `python3 scripts/redirects.py live`，并关掉 Cloudflare 旧的 Bulk Redirect 规则。
- [x] 撤下 12-09 上线的 11 个薄页面（12-10 已完成，见发现 3）。
- [x] `/cursive-letters/` 改成跳转到 `/cursive-letters-a-z.html` 的跳转页，29 个指向它的链接已改指 A–Z 页（12-10，`29f7a67`）。之后在 Cloudflare 补一条真正的 301。
- [x] 修内链（12-10，`29f7a67`）：A–Z 页和练习纸页补齐 26 个字母链接；导航 "Fonts" 等指向 301 的链接改为最终 URL；去掉 1 个 404 链接。
- [x] 补内链（12-10，`61ee558`）：字母表博客 1→30、纹身页 1→5、Instagram 博客 2→4、巴西页 2→8；首页加 A–Z 字母行；修好 9 处因删链接而断掉的句子。
- [ ] 在 Search Console 重新提交 sitemap。
- [ ] 做完"技术小项"里的前四项。12-11：404 页、删 `_redirects`/`_headers`、占位页改 301、样张页和扩展弹窗 noindex 已在仓库完成；占位页的 301、404 页和缓存头由 `nginx.conf` 提供；Cloudflare 的 HTML 缓存规则可选（`docs/architecture.md` 第 7 节）。

### 第 2–4 周（12-17 → 01-06）：字母页改版，一次到位

- [ ] 字母页新结构：手写大写和小写图 → 笔顺步骤 → 该字母的练习纸下载 → 连笔和易混字母 → 复制粘贴表格 → FAQ（加 FAQPage 结构化数据）。
- [ ] title 统一为 `Cursive B: How to Write a Capital and Lowercase b in Cursive`，同时覆盖 "cursive b" 和 "b in cursive" 两种搜法。
- [ ] 做 26 张单字母练习纸（PNG 和 PDF）。
- [ ] 按搜索量先改 b、k、l、s、d、m、n、p、c、w、i、g，再改其余 14 个。
- [ ] 内链：每页加上一个和下一个字母；全站导航加 "Cursive Letters"；首页字母表里 26 个字母各自链到对应页面。
- [ ] 重写数字页（草稿在 `drafts/thin-pages-2026-12/`，目标 "cursive numbers" 5,400，KD 29）：0–9 手写图、写法、练习纸，再放 Unicode 数字。达标后放回 `/cursive-numbers-generator.html`。
- [ ] `/cursive-name-generator.html`：看 Search Console 里它下线前有没有展示。有就从 git 历史恢复并恢复导航里的 "Names"；没有就 301 到 `/copy-and-paste-cursive-signature.html`。
- [ ] 改完后提交 IndexNow，在 Search Console 对前 12 个字母页请求编入索引。之后字母页进入冻结。

### 第 5–8 周（01-07 → 02-03）：扩展相邻的低难度词

- [ ] 字母表：给 `/blog/cursive-alphabet-chart/` 加可下载的 PDF 字母表（大写、小写、合并三个版本）。相关词合计约 14,000（见附录 A）。
- [ ] 新建大写字母页，目标 "cursive capital letters"（6,600，KD 28）和 "uppercase cursive letters"（2,400，KD 16），链到 26 个字母页。
- [ ] 单词页（草稿在 `drafts/thin-pages-2026-12/`）按新页面门槛重写后逐个重新上线，顺序：love（6,600）、happy（2,400）、thank you（1,600）、happy birthday、I love you。每周不超过 5 个。扩到人名和月份之前先查搜索量。
- [ ] 纹身：给 `/cursive-tattoo-font.html` 加内链（签名页、font generator、首页）；决定是否把仓库根目录里的纹身相关页面发布到 `public/`。
- [ ] 博客：恢复 `/blog/` 索引页；发布草稿 `how-to-write-in-cursive` 和 `fancy-cursive-fonts`；4 篇手写教程旧文（见附录 B）按 Search Console 数据决定恢复还是 301。
- [ ] 婚礼页（已撤下）：先查 "wedding cursive font" 的搜索量。不到 500 就放弃这个页面，否则按门槛重写后上线。

### 第 9–13 周（02-04 → 03-10）：外链和复盘

- [ ] 把两款 OFL 字体提交到字体站（按 `font-directory-tracker.xlsx`）。先把 `/free-fonts/` 两个字体页发布到 `public/`，作为收录页的链接目标。
- [ ] 练习纸外联：找 20–30 个整理 "free cursive worksheets" 的教师和家庭教育博客，发单字母练习纸和字母表。每张练习纸和字母表做一个 Pinterest 图钉。
- [ ] 做竞品分析里标了"高"的渠道：listyourtool、twelve.tools，以及 2–3 个同类文字工具站的友链。不做评论群发。
- [ ] 第 60 天和第 90 天各复盘一次：排名 8–20 的页面加内容和内链；60 天仍没有展示的页面先查索引状态；不满 90 天不下线。
- [ ] 速度：用 PageSpeed Insights 测首页、字母页、工具页三个模板，加上 Cloudflare 的 HTML 缓存规则。

### 每周固定动作（周一，约 30 分钟）

- 看 Search Console：索引页数变化、新增的 404、排名 8–20 的查询。
- 抓一遍内链，确认没有指向 301 或 404 的链接。
- 把本周上线和改动的 URL 记到 `docs/TODO.md`。

## 目标

点击和展示的目标要等第 1 周基线出来后再定。下面是不依赖基线的检查点。

| 时间 | 检查点 |
| --- | --- |
| 第 7 天 | 所有可索引页面都有 GA4；没有内链指向 301 或 404；没有 301 的终点是 404；Search Console 基线已记录 |
| 第 30 天 | 26 个字母页都换成新结构并冻结；sitemap 里的 URL 至少 70% 已索引 |
| 第 60 天 | 26 个字母页全部已索引；至少 10 个字母页在各自的 "cursive X" 查询上平均排名进前 30 |
| 第 90 天 | 至少 5 个字母页进前 10；至少拿到 10 个非目录类的外链域名 |

## 附录 A：关键词机会

数据来自 `cursive_keywords_KD10-30_volume1000plus.xlsx`（月搜索量，KD）。

| 类别 | 关键词 | 现有页面 |
| --- | --- | --- |
| 单个字母 | cursive b 27,100（30）、cursive k 27,100（30）、cursive l 22,200（24）、s in cursive 22,200（25）、cursive d 22,200（26）、cursive m 22,200（26）、cursive n 18,100（30）、cursive p 18,100（30）、cursive c 12,100（24）、cursive w 6,600（29）、capital i in cursive 6,600（27）、capital g in cursive 6,600（28）、cursive u 5,400（30）、cursive j capital 3,600（19） | `/cursive-letters/*-in-cursive/` |
| 练习纸 | cursive practice sheets 9,900（24）、cursive handwriting worksheets 8,100（30）、cursive alphabet practice sheets 5,400（25）、cursive writing alphabet worksheets 5,400（24）、cursive alphabet worksheets 2,900（22） | `/printable-cursive-handwriting-practice-sheets.html`、`/cursive-alphabet-practice-sheet.html` |
| 字母表 | cursive alphabet chart 6,600（15）、cursive chart 2,400（16）、letters in cursive chart 1,900（14）、cursive alphabet printable 1,900（18）、printable cursive alphabet chart 1,300（15） | `/blog/cursive-alphabet-chart/` |
| 大写 | cursive capital letters 6,600（28）、cursive uppercase 2,900（22）、uppercase cursive letters 2,400（16） | 无 |
| 单词 | love in cursive 6,600（23）、happy in cursive 2,400（16）、thank you cursive 1,600（18）、april in cursive 1,000（19）、emily in cursive 1,000（20） | `/words/`（已撤下，需重写） |
| 数字 | cursive numbers 5,400（29） | `/cursive-numbers-generator.html`（已撤下，需重写） |
| 纹身 | font tattoo writing 8,100（24）、cursive handwriting for tattoos 2,900（19）、cursive writing tattoo fonts 2,900（23）、cursive tattoo font 2,400（22） | `/cursive-tattoo-font.html` |

## 附录 B：需要 301 的 URL

| URL（现状） | 建议去向 |
| --- | --- |
| `/cursive-text-generator.html`（200）、`/cursive-text-generator/`（200 noindex） | `/` |
| `/copy-and-paste/`（404） | `/`，并把指向它的旧跳转行改成直达 `/` |
| `/cursive-name-generator.html`（404） | 恢复，或 `/copy-and-paste-cursive-signature.html` |
| `/cursive-practice-sheets.html`（404） | `/printable-cursive-handwriting-practice-sheets.html` |
| `/cursive-compatibility.html`（404） | `/` |
| `/blog/`（404） | 第 5–8 周恢复索引页；恢复前先 302 到 `/` |
| `/blog/how-to-use-cursive-practice-sheets/`（404） | `/printable-cursive-handwriting-practice-sheets.html` |
| `/blog/cursive-signature-styles/`（404） | `/copy-and-paste-cursive-signature.html` |
| `/blog/how-to-write-beautiful-cursive/`、`/blog/what-is-cursive/`、`/blog/how-to-write-cursive-words/`、`/blog/how-to-write-your-name-in-cursive/`（404） | 有展示就恢复，否则 `/cursive-letters-a-z.html` |
| `/blog/cursive-font-on-iphone/`、`/blog/how-to-type-in-cursive/`、`/blog/cursive-text-platform-guide/`、`/blog/cursive-text-shows-boxes/`、`/blog/is-cursive-text-accessible/`、`/blog/unicode-cursive-vs-cursive-fonts/`（404） | 有展示就恢复，否则 `/` |
| `/cursive-signature-with-heart.html`（404） | `/copy-and-paste-cursive-signature.html` |
| `/free-fire-font-generator.html`、`/small-text-generator.html`（404） | `/fancy-text-generator.html` |
| `/chrome-extension/`（200 noindex） | `/chrome-extension.html` |
| `/cursive-letters/`（200，173 词） | `/cursive-letters-a-z.html` |
| 跳到 `/aesthetic-username-generator.html`、`/roblox-username-generator.html` 的旧行（两跳） | 分别改为直达 `/aesthetic-fonts.html`、`/fancy-text-generator.html` |

## 附录 C：薄页面（正文词数）

除 `/cursive-letters/` 外，下表页面已于 12-10 撤下，见发现 3。

| 页面 | 词数 |
| --- | --- |
| `/cursive-numbers-generator.html` | 38 |
| `/wedding-cursive-font-generator.html` | 40 |
| `/cursive-font-for-instagram-tiktok.html` | 42 |
| `/words/` | 49 |
| `/words/faith-in-cursive/` | 61 |
| `/words/family-in-cursive/` | 62 |
| `/words/happy-birthday-in-cursive/` | 63 |
| `/words/merry-christmas-in-cursive/` | 63 |
| `/words/thank-you-in-cursive/` | 63 |
| `/words/blessed-in-cursive/` | 64 |
| `/words/i-love-you-in-cursive/` | 67 |
| `/cursive-letters/` | 173 |
