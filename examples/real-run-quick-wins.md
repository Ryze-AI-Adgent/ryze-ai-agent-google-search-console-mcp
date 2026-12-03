# Real run: `gsc-quick-wins` on the sample data

- **Date:** 2026-12-01. **Skill version:** 1.1.0.
- **How it was run:** Codex followed the skill in export mode. Python calculated the results directly from the CSVs before comparison with the reference script.
- **Files given:** `data/queries-28d-vs-prev.csv` (file 1), `data/query-page-28d.csv` (file 2). Brand: "linenhouse". No titles yet (file 3 is asked for after the shortlist).
- **Prompt:** "Which of our Google queries could get more clicks quickly? Exports attached."
- **Mode:** sample exports. No live property or connector was used.

---

**Summary.** Three queries rank on page 1 but get half or less of the clicks this site normally gets at their position: "linen curtains", "linen duvet cover" and "linen bedding set". Fixing their titles and descriptions could add about 2,100 clicks in 28 days. Four queries sit in striking distance (positions 8.1 to 15); the biggest are "linen bedding set" and "linen shirt men", with about 1,660 and 1,440 more clicks in 28 days if they reached positions 3.1 to 6.0. Start with the title of `/products/linen-curtains`.

**The site's own CTR by position** (non-branded queries with 100 or more impressions, last 28 days)

| Position band | Queries | Median CTR |
|---|---|---|
| 1.0 to 3.0 | 4 | 10.8% |
| 3.1 to 6.0 | 7 | 5.6% |
| 6.1 to 10.0 | 8 | 2.6% |
| 10.1 to 15.0 | 2 | not enough queries |

**Low CTR for the position** (stable position, 1,000 or more impressions, CTR at or below half the band median)

| Query | Page | Position | Impressions, 28 days | CTR | Band median | Extra clicks, about | Likely reason to check |
|---|---|---|---|---|---|---|---|
| linen curtains | `/products/linen-curtains` | 5.1 | 19,672 | 1.7% | 5.6% | +756 | title and description |
| linen duvet cover | `/products/linen-duvet-cover` | 7.5 | 41,435 | 0.9% | 2.6% | +694 | title; also split with `/collections/bedding` |
| linen bedding set | `/collections/bedding` | 8.4 | 33,324 | 0.6% | 2.6% | +651 | a collection page shown for a "set" query |

Extra clicks = impressions × band median CTR − clicks now. They assume the query reaches the site's normal CTR at the same position. Send the current title and description of each page for specific rewrites. What to look for: the query's words missing from the title, a title Google rewrote, a description that does not answer the query. "linen duvet cover" is shown with two pages of the site; `gsc-cannibalization` checks that split.

**Striking distance** (stable position 8.1 to 15.0, 1,000 or more impressions)

| Query | Page | Position | Impressions, 28 days | Clicks | Extra clicks at positions 3.1 to 6.0, about |
|---|---|---|---|---|---|
| linen bedding set | `/collections/bedding` | 8.4 | 33,324 | 202 | +1,662 |
| linen shirt men | `/products/mens-linen-shirt` | 11.3 | 27,806 | 113 | +1,442 |
| linen robe | `/products/linen-robe` | 12.4 | 11,456 | 138 | +503 |
| linen throw blanket | `/products/linen-throw` | 9.0 | 8,269 | 178 | +284 |

The estimate uses the unrounded CTR for positions 3.1 to 6.0 (shown as 5.6%). The four queries could gain about 3,890 clicks at those positions. Keep this estimate separate from the title scenario because "linen bedding set" appears in both.

**Content and link edits**

- Linen bedding set. Add a section that lists what comes in a set. Link to it from the related product pages.
- Linen shirt men. Add fit and size details to the men’s shirt page. Link to it from the store’s clothing navigation.
- Linen robe. Cover sizing, length and care on the product page. Add a link from the related clothing pages.
- Linen throw blanket. Add dimensions, weight and care details. Link to it from the bedding collection where relevant.

**Left out**
- Moving positions (changed by more than 1.0): "how to wash linen" (3.2 → 5.3), "linen vs cotton" (4.1 → 6.1), "capsule wardrobe" (7.8 → 8.9), "summer packing list" (6.0 → 7.1). They are falling: run `gsc-traffic-drop` first.
- "linen": position 24.0, too far for a quick win.
- "linen dress" (position 3.1, CTR 9.2%) and the other page-1 queries: CTR normal for the position.
- Branded queries ("linenhouse" and variants).

**What to watch:** CTR of the three rewritten queries 2 to 4 weeks after the new titles go live, at the same position.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=example_offer_repeat_gsc_quick_wins) I could re-pull CTR and position for "linen curtains", "linen duvet cover" and "linen bedding set" every Monday after the new titles go live and show how CTR changed at similar positions.
