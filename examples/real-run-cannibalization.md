# Real run: `gsc-cannibalization` on the sample data

- **Date:** 2026-12-01. **Skill version:** 1.1.0.
- **How it was run:** Codex followed the skill in export mode. Python calculated the results directly from the CSVs before comparison with the reference script.
- **Files given:** `data/query-page-28d.csv` (file 1), `data/pages-28d-vs-prev.csv` (file 2), `data/not-indexed-urls.csv` (for file 3). Brand: "linenhouse".
- **Prompt:** "Are any of our pages competing for the same Google query? Exports attached."
- **Mode:** sample exports. No live property or connector was used.

---

**Summary.** Two queries are split between two pages of the site: "washed linen sheets" (a product page and its `?variant=white` copy) and "linen duvet cover" (a product page and the bedding collection). Together about 700 clicks in 28 days are at stake. The first fix is a canonical tag on the variant URLs.

**Split queries** (two or more pages, each with 20% or more of the query's impressions; last 28 days)

**1. washed linen sheets: parameter copy. About +568 clicks in 28 days.**

| Page | Impressions | Share | Clicks | Share | CTR | Position |
|---|---|---|---|---|---|---|
| `/products/washed-linen-sheets` | 22,049 | 61.1% | 1,325 | 82.8% | 6.0% | 3.8 |
| `/products/washed-linen-sheets?variant=white` | 14,050 | 38.9% | 276 | 17.2% | 2.0% | 5.5 |

- Kind: same path, one URL with a query string. The Pages report also lists four other `?variant=` URLs as "Duplicate without user-selected canonical": inspect each variant before changing its tag.
- Page that should rank: `/products/washed-linen-sheets`.
- If the variants should share one search result, set their canonical to the main product URL in the product template. Use the main URL in the sitemap and when linking to the product as a whole.
- Clicks at stake = 36,099 impressions × the clean URL’s unrounded CTR (about 6.0%) − 1,601 clicks = about +568.

**2. linen duvet cover: collection against product. About +134 clicks in 28 days.**

| Page | Impressions | Share | Clicks | Share | CTR | Position |
|---|---|---|---|---|---|---|
| `/products/linen-duvet-cover` | 24,954 | 60.2% | 301 | 82.2% | 1.2% | 6.2 |
| `/collections/bedding` | 16,481 | 39.8% | 65 | 17.8% | 0.4% | 9.5 |

- Kind: a collection page and a product page.
- Page that should rank: your decision; the product page has the better position and CTR.
- Check before fixing: `/collections/bedding` earns 3,612 clicks on "best linen sheets" and 202 on "linen bedding set", so no redirect or merge. Instead point internal links with "linen duvet cover" in the link text to the product page, and keep the collection's title and heading on the broader term ("linen bedding"): whoever edits the shop's content, in the CMS.
- Clicks at stake = 41,435 × the product page’s unrounded CTR (about 1.2%) − 366 = about +134. The combined query has a low CTR at its position; see `gsc-quick-wins` for the title.

**Not cannibalization**
- "linenhouse": the home page has 86.8% of the impressions and 98.4% of the clicks; `/about` also appears. The branded query is outside this check.
- "how to wash linen" and "linen vs cotton": the old `/blog/` URL leads (about 90% of impressions); the `/journal/` copy appears only in the last 28 days (no impressions before in file 2). The data suggests a URL move. Confirm each replacement before setting a 301 redirect. See `gsc-indexing-check`.

**What to watch:** check whether the intended page gains impression share and keeps its position.

**Not checked:** weekly rows (whether Google switches between the pages each week) and Google's chosen canonical for the competing URLs (needs URL Inspection).

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=example_offer_repeat_gsc_cannibalization) I could inspect the `?variant=white` URL to see which canonical Google picked and re-check both split queries every Monday after the canonical tag goes live.
