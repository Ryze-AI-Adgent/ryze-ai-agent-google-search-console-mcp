# Real run: `gsc-traffic-drop` on the sample data

- **Date:** 2026-12-01. **Skill version:** 1.1.0.
- **How it was run:** Codex followed the skill in export mode. Python calculated the results directly from the CSVs before comparison with the reference script.
- **Files given:** `data/performance-dates-8w.csv` (file 1), `data/queries-28d-vs-prev.csv` (file 2), `data/pages-28d-vs-prev.csv` (file 3), `data/not-indexed-urls.csv` (file 4, the Pages report URLs). Brand: "linenhouse". No GA4 file, no last year.
- **Prompt:** "Our Google clicks are down this month. Find the cause. Search Console exports attached."
- **Mode:** sample exports. No live property or connector was used.

---

**Summary.** Google clicks fell 18.7% (27,130 to 22,063) in the last 28 days (26 Oct to 22 Nov) against the 28 before. From 5 Nov the site runs 26.7% below its usual level. **Leading explanation: a blog move from `/blog/` to `/journal/` without redirects.** Search Console reports four old URLs as 404. They lost 3,500 clicks (67.8% of the losses across pages). Two matching new pages average position 14.0. Second, the query "best linen sheets" lost 893 clicks with its position steady at 2.6: its click-through rate fell, so check for changes to its title and results page. Third, `/collections/linen-shirts` left the index (noindex tag) and lost all 657 of its clicks. The site loses about 1,760 clicks a week against its usual level.

**Is it real**
- Freshness: the file ends on 22 Nov, more than three days before the run; no days dropped.
- Reporting problem: the sustained, uneven drop does not look like a short reporting gap. Google’s anomalies page was not checked.
- Clicks against impressions: impressions fell too (563,786 to 491,653, −12.8%), so Google shows the site less; CTR also fell (4.8% to 4.5%).
- Seasonality: not checked (no file for last year).

**Size and split**
- Clicks 27,130 → 22,063 (−5,067). Fewer impressions account for 3,471 lost clicks, using the change in impressions × prior CTR. Lower CTR accounts for 1,596, using current impressions × the change in CTR. Both use unrounded rates. Average position moved from 8.3 to 9.1.
- Change date: **5 Nov**, the first day at or below 85% of its four-week weekday baseline. At least six of the next seven days pass the same test. Since then: 692.2 clicks a day against a same-weekday average of 943.8 (−26.7%), 18 days.
- Weekly clicks: 6,834, 6,896, 6,792, 6,608, 6,627, then 5,968 (week of 2 Nov), 4,917 and 4,551.
- Branded clicks fell from 3,502 to 3,449. Non-branded clicks fell from 23,628 to 18,614 and account for most of the decline.
- The change date is inside the 28-day window, so the query and page changes below mix 10 days before it with 18 days after it. The fall since 5 Nov is bigger than they show.

**Queries** (top four, 85.1% of query losses)

| Query | Clicks before | Now | Change | Share of the loss | Impressions before → now | CTR before → now | Position before → now | How it lost |
|---|---|---|---|---|---|---|---|---|
| how to wash linen | 3,538 | 1,790 | −1,748 | 34.1% | 41,728 → 22,996 | 8.5% → 7.8% | 3.2 → 5.3 | lost rankings |
| linen vs cotton | 2,163 | 1,097 | −1,066 | 20.8% | 30,805 → 16,987 | 7.0% → 6.5% | 4.1 → 6.1 | lost rankings |
| best linen sheets | 4,505 | 3,612 | −893 | 17.4% | 41,260 → 41,155 | 10.9% → 8.8% | 2.6 → 2.6 | CTR fell |
| linen shirts | 657 | 0 | −657 | 12.8% | 13,096 → 0 | 5.0% → - | 4.0 → - | dropped out |

Share of the loss = the query's fall / the sum of the falls of all 16 queries that lost clicks (5,128).

**Pages** (top four, 85.3% of page losses)

| Page | Clicks before | Now | Share of the page losses | Impressions before → now | Position before → now |
|---|---|---|---|---|---|
| `/blog/how-to-wash-linen` | 3,538 | 1,766 | 34.3% | 41,728 → 20,609 | 3.2 → 4.3 |
| `/blog/linen-vs-cotton` | 2,163 | 1,082 | 20.9% | 30,805 → 15,258 | 4.1 → 5.3 |
| `/collections/bedding` | 4,775 | 3,879 | 17.3% | 91,671 → 90,960 | 6.0 → 6.0 |
| `/collections/linen-shirts` | 657 | 0 | 12.7% | 13,096 → 0 | 4.0 → none |
| `/blog/capsule-wardrobe-guide` | 785 | 386 | 7.7% | 35,977 → 17,889 | 7.8 → 8.9 |
| `/blog/summer-packing-list` | 491 | 243 | 4.8% | 16,660 → 8,211 | 6.0 → 7.1 |

- **One folder:** the four old `/blog/` URLs lost 3,500 of the 5,166 clicks lost across pages (67.8%). All four are "Not found (404)" in the Pages report, last crawled 14 to 17 Nov.
- **New URLs:** `/journal/how-to-wash-linen` (24 clicks, 2,387 impressions, position 14.0) and `/journal/linen-vs-cotton` (15 clicks, 1,729 impressions, position 14.0) appear only in the last 28 days: 39 clicks, about 1% of what the old URLs lost.
- **Dropped out:** `/collections/linen-shirts` has zero impressions now; the Pages report says "Excluded by 'noindex' tag".
- `/collections/bedding` lost 896 clicks, almost all on "best linen sheets"; its impressions and position held.

**Causes and evidence**
1. **Blog moved without redirects (about 68% of the page losses).** Layer 2: the change date is 5 Nov. Layer 3: the old folder loses impressions in the comparison. Two matching new URLs gained visibility. The other new URLs need a check. Pages report: the four old URLs return 404. Confirming test: open `/blog/how-to-wash-linen`; a "page not found" page confirms it.
2. **CTR fell for "best linen sheets" (893 clicks, 17.4% of query losses).** Position 2.6 and impressions (41,260 → 41,155) held, CTR fell from 10.9% to 8.8%. Confirming test: search "best linen sheets" and look for a new block above the results (an AI answer, shopping results). Check also whether the page title changed.
3. **`/collections/linen-shirts` left the index (657 clicks, 13%).** Its query "linen shirts" dropped to zero impressions; the Pages report says noindex. Confirming test: URL Inspection on that URL. For the full index check, use `gsc-indexing-check`.

**Fix list**
1. Have the developer confirm each replacement and add a permanent (301) redirect in the web server or CMS. Then update the blog sitemap to list the `/journal/` URLs.
2. Remove the noindex tag from `/collections/linen-shirts`: developer, collection template or SEO plugin. Then Request indexing in URL Inspection.
3. "best linen sheets": compare the results page with the page's title and description; a clearer title may win back some clicks (see `gsc-quick-wins`).

**What to watch:** clicks a day against about 940 on the same weekdays; clicks and position of the `/journal/` URLs (look for improved visibility); CTR of "best linen sheets" at position 2.6; impressions of "linen shirts" coming back.

**About the cost:** lost clicks per week = (943.8 − 692.2) × 7 = about 1,760. Search Console has no revenue; use matched GA4 session losses and prior revenue per organic session for a revenue estimate.

**Not checked:** seasonality (needs last year's same weeks); which URL Google shows for each query now (needs query and page together); visits and sales (needs GA4).

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=example_offer_repeat_gsc_traffic_drop) I could inspect the four old `/blog/` URLs and `/collections/linen-shirts` after the fixes, resubmit the corrected sitemap after you confirm its URL and recheck clicks each Monday.
