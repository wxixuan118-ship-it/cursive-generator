# 撤下的薄页面（2026-12-10）

这 11 个页面 2026-12-09 上线（`b930974`），2026-12-10 撤下：每页正文只有 38–67 个词，没有站点头部、页脚、结构化数据和 GA4。`drafts/` 不在 `public/` 下，不会发布。

| 原线上 URL | 草稿位置 |
| --- | --- |
| `/cursive-numbers-generator.html` | `public/cursive-numbers-generator.html` |
| `/wedding-cursive-font-generator.html` | `public/wedding-cursive-font-generator.html` |
| `/cursive-font-for-instagram-tiktok.html` | `public/cursive-font-for-instagram-tiktok.html` |
| `/words/` | `public/words/index.html` |
| `/words/{blessed,faith,family,happy-birthday,i-love-you,merry-christmas,thank-you}-in-cursive/` | `public/words/*/index.html` |

只被这些页面使用的资源也一起移到了这里：`public/assets/cursive-examples.css`、`public/assets/cursive-examples.js`、`public/assets/cursive-words/*.svg`。

## 重新上线前

按 `docs/seo-audit-90-day-plan.md` 的新页面门槛重写：

- 用共享布局（头部、页脚、GA4、结构化数据）。
- 正文不少于 650 词（`python3 scripts/check-content-length.py` 通过），且不是套模板换词。
- 至少 1 张原创图。
- `onpage-audit` 不低于 95 分。
- 至少 3 个正文内链指向它。

另外：

- `/cursive-font-for-instagram-tiktok.html` 和 `/instagram-font-generator.html` 抢同一个词，建议不再单独上线。
- 婚礼页先查 "wedding cursive font" 的搜索量再决定是否重做。

重新上线时，把文件 `git mv` 回 `public/` 的原路径，再加回 sitemap 和 `indexnow-urls.txt`。
