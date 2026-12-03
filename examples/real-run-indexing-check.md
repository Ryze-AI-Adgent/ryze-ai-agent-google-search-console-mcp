# Real run: `gsc-indexing-check` on the sample data

- **Date:** 2026-12-01. **Skill version:** 1.1.0.
- **How it was run:** Codex followed the skill in export mode. Python calculated the results directly from the CSVs before comparison with the reference script.
- **Files given:** `data/pages-indexing-reasons.csv` (file 1), `data/not-indexed-urls.csv` (file 2), `data/pages-28d-vs-prev.csv` (file 3), `data/sitemaps.csv` and `data/sitemap-urls.csv` (file 4). The user said products, collections and articles should be indexed. Product variants should use the main product URL. Cart, account, tags and pagination should stay out.
- **Prompt:** "Why are some of our pages not indexed? Which ones matter? Exports attached."
- **Mode:** sample exports. No live property or connector was used.

---

**Summary.** The report lists 42 excluded pages. Start with four blog URLs reported as 404 and the noindexed `/collections/linen-shirts` category. All five are in sitemaps and earned 7,634 clicks in the previous 28 days and 3,477 in the latest period. Two intended journal articles with no prior clicks need a follow-up check. One old sitemap cannot be fetched. The first fix: 301 redirects from the four old blog URLs to their `/journal/` URLs.

**Reasons**

| Reason | Source | Pages | Group |
|---|---|---|---|
| Not found (404) | Website | 4 | fix if the page should be indexed |
| Excluded by 'noindex' tag | Website | 3 | fix if the page should be indexed |
| Duplicate without user-selected canonical | Website | 4 | fix if the page should be indexed |
| Crawled - currently not indexed | Google systems | 14 | Google's choice |
| Discovered - currently not indexed | Google systems | 6 | Google's choice |
| Alternate page with proper canonical tag | Website | 8 | leave alone |
| Page with redirect | Website | 3 | leave alone |

The file holds no count of indexed pages, so the share of not-indexed pages is not given.

**Priority URLs**

| URL | Reason | Clicks, previous 28 days | Last 28 days | In sitemap | Why it matters | Fix |
|---|---|---|---|---|---|---|
| `/blog/how-to-wash-linen` | Not found (404) | 3,538 | 1,766 | `sitemap-blog.xml` | earned clicks; in a sitemap | 301 to `/journal/how-to-wash-linen` |
| `/blog/linen-vs-cotton` | Not found (404) | 2,163 | 1,082 | `sitemap-blog.xml` | earned clicks; in a sitemap | 301 to `/journal/linen-vs-cotton` |
| `/blog/capsule-wardrobe-guide` | Not found (404) | 785 | 386 | `sitemap-blog.xml` | earned clicks; in a sitemap | 301 to `/journal/capsule-wardrobe-guide` |
| `/collections/linen-shirts` | Excluded by 'noindex' tag | 657 | 0 | `sitemap-products.xml` | a category; earned clicks; in a sitemap | remove the noindex |
| `/blog/summer-packing-list` | Not found (404) | 491 | 243 | `sitemap-blog.xml` | earned clicks; in a sitemap | 301 to `/journal/summer-packing-list` |

The click totals cover the full comparison period. The export only tells us when each old URL was last crawled.

**Patterns**
- **Moved without redirects:** Google reports four old URLs as 404. For follow-up, `/journal/capsule-wardrobe-guide` and `/journal/summer-packing-list` show “Crawled - currently not indexed”. Check the redirects and inspect these URLs after the fixes.
- **Noindex by mistake:** `/collections/linen-shirts` is a category in the products sitemap with a noindex tag. It had 657 clicks before and none now. `/cart` and `/account/login` also have noindex: correct, leave them.
- **Parameter duplicates:** four `/products/washed-linen-sheets?variant=` URLs are "Duplicate without user-selected canonical". Check the declared and Google-selected canonicals for these variants. If the clean URL should rank, set it as the canonical for each variant and confirm the choice in URL Inspection.
- **Thin pages:** 12 `/blog/tag/` pages ("Crawled - currently not indexed") and 6 `/blog/page/` pagination pages ("Discovered - currently not indexed"): leave them out of the sitemaps as intended.

**Sitemaps**
- `/old-sitemap.xml`: "Couldn't fetch", submitted 15 Jan 2023, 0 pages. Confirm whether the sitemap is obsolete before removing it.
- 5 sitemap URLs are not indexed for a "fix" reason (the table above). `sitemap-blog.xml` should list the `/journal/` URLs instead of the `/blog/` ones.
- The child sitemaps list 2, 16 and 5 URLs, matching their discovered counts. The sitemap index reports 23.

**Fix list**
1. Add 301 redirects from the four `/blog/` URLs to their `/journal/` URLs: developer, web server or CMS redirect settings. Then change `sitemap-blog.xml` to list the `/journal/` URLs.
2. Remove the noindex tag from `/collections/linen-shirts`: developer, collection template or SEO plugin. Then Request indexing in URL Inspection.
3. Add a canonical tag to `/products/washed-linen-sheets` on every `?variant=` URL: developer, product template.
4. Have the Search Console owner check `/old-sitemap.xml`. Remove it if obsolete or restore access if active.

**Leave alone:** "Alternate page with proper canonical tag" (8 `?utm_source=` URLs: the canonical works); "Page with redirect" (3 `http://` URLs redirecting to `https://`); noindex on `/cart` and `/account/login`.

**Not checked:** the current status of each priority URL (URL Inspection, one at a time); indexed page count.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=example_offer_repeat_gsc_indexing_check) I could inspect the five priority URLs after the fixes, remove `old-sitemap.xml` and resubmit `sitemap-blog.xml` once you confirm each, and re-check the indexing summary every Monday.
