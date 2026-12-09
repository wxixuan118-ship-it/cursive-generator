# 待办清单（TODO）

更新于 2026-12-09。依据：本地两个副本与 GitHub `main`（`b930974`）逐文件比对、全部分支历史比对，以及今天上线时留下的未完成项。做完一项就勾掉；整项完成后删除。

## 本地未提交改动盘点（2026-12-09）

| 位置 | 结论 |
| --- | --- |
| `cg-onpage-fixes`（worktree，分支 `content-images-2026-10-22`） | 今天改的 137 个文件已在 `b930974` 上线。本地仍有 57 个文件与线上不同，差别只是上线时去掉的失效链接。`cursive-seo-redirect.caddy` 没有提交（Anysites 不读 Caddy 文件）。 |
| `cursive-generator`（主 checkout） | 本地 `main` 停在 10-08 的 `fdcb2ab`，同一提交已以 `ed52e22` 推送；之后本地撤销的 "Add high-contrast showcase images" 也已以 `31c2820` 在 GitHub 上。工作区约 246 个文件是 9-27、9-30、10-11 的旧改动（favicon、共享布局、首页 house-ad 实验），已被 `main` 后续提交取代，**不要推送**。真正从未推送过的只有 3 篇博客草稿和 `scripts/apply-site-layout.mjs`（见下文）。 |
| 本地分支 | `layout-fixes`、`onpage-fixes`、`content-images`、`consolidation-on-main`、`font/ctg-everly-script` 的提交都已在 GitHub。 |
| `saas`（另一个仓库） | 上次推送（10-11）后只改了 `.env`，属于密钥文件，不应提交。 |

## P0：今天上线后的收尾

- [ ] **决定 `/cursive-text-generator.html` 的去留。** 今天的改动把站内指向它的链接都改成了首页，并把它移出了 sitemap，但页面仍然在线（200），没有 301，成了没有内链的孤立页。这与 11-17 的 "Restore cursive-text-generator.html as a standalone page" 方向相反。二选一：
  - 合并到首页：在 `../cloudflare-redirects/cloudflare-bulk-redirects.csv` 加一行 `/cursive-text-generator.html → /`（301），再到 Cloudflare 后台导入列表 `ctg_redirects`。Anysites 不读 `_redirects` 和 Caddyfile。
  - 保留独立页：恢复首页、`cursive-font-generator.html`、`blog/cursive-alphabet-chart/` 里的链接和 sitemap 条目。
- [ ] **提交新 URL 收录。** `indexnow-urls.txt` 自 10-22 后没有更新。加入今天新上线的 URL，然后运行 `npm run indexnow`，并在 GSC 重新提交 sitemap：
  - 18 个字母页：`/cursive-letters/{d,f,g,h,i,l,m,n,o,p,q,s,t,u,v,x,y,z}-in-cursive/`
  - `/words/` 和 7 个单词页：`blessed`、`faith`、`family`、`happy-birthday`、`i-love-you`、`merry-christmas`、`thank-you`（`/words/<词>-in-cursive/`）
  - `/cursive-tattoo-font.html`、`/wedding-cursive-font-generator.html`、`/cursive-numbers-generator.html`、`/cursive-font-for-instagram-tiktok.html`
- [ ] **同步或弃用 `cg-onpage-fixes`。** 本地那 57 个文件还带着失效链接，从这里再推送会把链接带回来。用 `main` 的版本覆盖本地，或者不再使用这个 worktree。

## P1：上线时去掉的链接（目标页补齐后再加回）

今天的新模板链接了一些不在 `public/` 里的页面。上线时已经去掉：行内链接保留文字，卡片整块删除。

- [ ] **10-22 已下线的页面。** 涉及 `/cursive-name-generator.html`（导航 "Names"、首页新区块 "Lettering, Names and Practice"）、`/blog/`（导航 "Blog"）、`/cursive-practice-sheets.html`、`/cursive-compatibility.html`、`/copy-and-paste/`。`docs/seo-roadmap.md` 把 `cursive name generator` 列为 ⭐⭐⭐。需要决定是否重建名字生成器和博客索引页；重建后恢复导航和首页链接。
- [ ] **纹身集群。** `/cursive-tattoo-font.html` 原本链接了 `tattoo-font-generator`、`chicano-font-generator`、`old-english-font-generator`、`gangster-font-generator`、`varsity-font-generator`、`college-block-font-generator`、`preppy-fonts`、`tattoo-cursive-letters-fonts`、`free-fonts/ctg-everly-script`、`free-fonts/ctg-signature-script`。这些页面在仓库根目录有源文件，但 9-21 起不在 `public/`，线上是 404。决定是否重新发布到 `public/`；发布后恢复纹身页里的链接和卡片。

## P1：未完成的内容

- [ ] **3 篇博客草稿（11-15，从未提交）。** 位于本地 `cursive-generator/scripts/blog/posts/`：`how-to-write-in-cursive`、`fancy-cursive-fonts`、`cursive-tattoo-font`（各有 `.html` 和 `.json`），线上是 404。先把这 6 个文件移出 iCloud 目录或提交进仓库，写完后用 `npm run blog` 生成并发布。注意 `cursive-tattoo-font` 和今天上线的 `/cursive-tattoo-font.html` 工具页抢同一个关键词，需要换角度或换 slug。
- [ ] **路线图第二批（见 `docs/seo-roadmap.md`）。** 纹身页和 TikTok 页今天已上线；签名、姓名、Discord 页面仍待核对，再决定更新还是新建。搜索量、竞争度、流量预估仍待数据验证。

## P2：仓库和环境清理

- [ ] **把仓库移出 iCloud。** `~/Documents` 开了“优化 Mac 储存空间”，`.git` 里的文件被卸载到云端，本地 `git status` 等命令会卡住。把仓库重新 clone 到不同步的目录（例如 `~/dev`），或对文件夹设“始终保留在此 Mac 上”。
- [ ] **弃用旧的 `cursive-generator` checkout。** 工作区是 9 月到 10 月的旧状态，不要从这里推送。先移出上面 3 篇草稿，再删除或归档。
- [ ] `scripts/apply-site-layout.mjs`（9-27，本地未提交）：确认还有用就提交，否则删除。
- [ ] `cursive-seo-redirect.caddy`：Anysites 不读，P0 第一项决定后删除。
- [ ] **PR #2 "Repair the live site's link tree"。** 从 10-05 开着，1 个提交、107 个文件，已落后 `main` 26 个提交。关闭，或 rebase 后重新审一遍。
- [ ] **分支 `seo/fancy-text-generator-audit-fixes`。** 还有 1 个未合并的提交 `9f0d846`（9-12，8 个签名风格页）。9-22 的整合已经把签名页合并（`fancy-cursive-signature.html` 现在 301），确认不要后关闭。
- [ ] **删除已合并或已被取代的远程分支：** `font/ctg-everly-script`（字体已在 `main`）、`seo/letters-a-z-hub`、`fix-sitemap-live-urls`、`fix-sitemap-minimal-xml`、`content-images-2026-10-22`、`layout-fixes-2026-10-22`、`onpage-fixes-2026-10-22`。
- [ ] **删除误嵌套的 `public/public/`。** 里面有 10 个字体文件、约 6.3 MB，9-22 引入，和 `public/assets/fonts/` 重复。
