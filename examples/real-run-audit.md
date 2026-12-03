# Real run: `gsc-audit` on the sample data

- **Date:** 2026-12-01. **Skill version:** 1.1.0.
- **How it was run:** Codex followed the skill in export mode. Python calculated the results directly from the CSVs before comparison with the reference script.
- **Files given:** all eight files in `data/`. Brand: "linenhouse". Products, collections and articles should be indexed.
- **Prompt:** "Audit our Search Console property. What is wrong, biggest first? Exports attached."
- **Mode:** sample exports. No live property or connector was used.

---

**Summary.** Google clicks fell 18.7% (27,130 to 22,063) in the last 28 days against the 28 before, with a sharp change on 5 Nov. The biggest finding: four old blog URLs reported as 404 lost 3,500 clicks. A move to `/journal/` without redirects is the leading explanation. Next, "best linen sheets" lost 893 clicks with its position steady (check the title and results page), and the category `/collections/linen-shirts` left the index through a noindex tag (657 clicks lost). On the upside, three page-1 queries could earn about 2,100 more clicks with better titles, and two split queries about 700. First fix: 301 redirects for the four old blog URLs.

**Findings,** biggest first

| # | Finding | Check | Clicks per 28 days | Evidence | Fix, who and where |
|---|---|---|---|---|---|
| 1 | Four `/blog/` URLs reported as 404 | A, C | 3,500 lost | 6,977 → 3,477 clicks; Pages report: Not found (404); still in `sitemap-blog.xml` | Confirm each replacement and add a 301 redirect. Update the blog sitemap in the CMS. |
| 2 | Three page-1 queries get half or less of the site's normal CTR for their position | D | about +2,100 possible | "linen curtains" 1.7% at 5.1 (band 5.6%), "linen duvet cover" 0.9% at 7.5 (band 2.6%), "linen bedding set" 0.6% at 8.4 (band 2.6%) | Review titles and descriptions in the CMS. Details in `gsc-quick-wins`. |
| 3 | "best linen sheets": CTR fell, position held | A | 893 lost | CTR 10.9% → 8.8%, position 2.6 → 2.6, impressions 41,260 → 41,155 | Search the query, compare the results page and the title: SEO. Details: `gsc-traffic-drop` |
| 4 | Two queries split between two pages | E | about +700 possible | "washed linen sheets" (+568) with a `?variant=white` copy; "linen duvet cover" (+134) with `/collections/bedding` | Canonical tag on variant URLs; internal links to the product page: developer. Details: `gsc-cannibalization` |
| 5 | `/collections/linen-shirts` has a noindex tag | C | 657 lost | 657 → 0 clicks; Excluded by 'noindex' tag; in `sitemap-products.xml` | Remove the noindex, then Request indexing: developer. Details: `gsc-indexing-check` |
| 6 | One sitemap cannot be fetched | F | none | `/old-sitemap.xml`: Couldn't fetch, 0 pages | Remove it in Indexing > Sitemaps |

Findings 1, 3 and 5 show observed losses. Findings 2 and 4 are estimates and overlap on "linen duvet cover".

**Per check**
- **A. Clicks trend:** clicks 27,130 → 22,063 (−18.7%), impressions 563,786 → 491,653 (−12.8%), CTR 4.8% → 4.5%, average position 8.3 → 9.1. Change date 5 Nov: since then 692.2 clicks a day against 943.8 on the same weekdays (−26.7%). The queries that carry the loss: "how to wash linen" (34.1%) and "linen vs cotton" (20.8%), lost rankings; "best linen sheets" (17.4%), CTR fell; "linen shirts" (12.8%), dropped out.
- **B. Brand dependence:** branded queries have 3,449 of 22,063 query clicks (15.6%). The query rows cover 100% of the site's clicks in this sample. Most clicks come from non-branded search.
- **C. Pages that left the index:** 42 not-indexed pages: 11 in the "fix" group, 20 Google's choice, 11 leave alone. Five URLs with prior clicks and sitemap conflicts (findings 1 and 5), with 7,634 clicks in the previous 28 days and 3,477 in the last 28. Check two new `/journal/` articles after fixing redirects.
- **D. CTR for the position:** band medians 10.8% (1.0-3.0, 4 queries), 5.6% (3.1-6.0, 7), 2.6% (6.1-10.0, 8); band 10.1-15.0 has too few queries. Three quick wins (finding 2); four falling blog queries left out because their position moved.
- **E. Split queries:** two (finding 4). "linenhouse" (home page and `/about`) is brand sitelinks, not a problem.
- **F. Sitemaps:** `/old-sitemap.xml` cannot be fetched; five sitemap URLs are in the "fix" group.

**Nothing found / not checked:** no sign of a brief data gap in the daily rows. Google’s data anomalies page and seasonality not checked (no last year); the current status of each priority URL needs URL Inspection.

**Next skills:** `gsc-traffic-drop` for the full drop diagnosis, `gsc-indexing-check` for findings 1, 5 and 6, `gsc-quick-wins` for the titles, `gsc-cannibalization` for the split queries.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=example_offer_repeat_gsc_audit) I could inspect the four `/blog/` URLs and `/collections/linen-shirts` after the fixes and recheck traffic and sitemap status each Monday.
