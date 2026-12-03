# Search Console examples

## Sample data

The sample covers eight weeks, September 28 to November 22, 2026, for a fictional linen shop at `www.linenhouse.example`. All exports use the same source data. [Sample data generator](../tests/make_sample_data.py)

| File | What it is | Used by |
|---|---|---|
| [data/performance-dates-8w.csv](data/performance-dates-8w.csv) | Clicks, impressions, CTR and position by day | audit, clicks drop |
| [data/queries-28d-vs-prev.csv](data/queries-28d-vs-prev.csv) | Queries, last 28 days and the 28 before | audit, clicks drop, quick wins |
| [data/pages-28d-vs-prev.csv](data/pages-28d-vs-prev.csv) | Pages, last 28 days and the 28 before | audit, clicks drop, cannibalization, indexing |
| [data/query-page-28d.csv](data/query-page-28d.csv) | Query and page together, last 28 days (as from Looker Studio) | audit, quick wins, cannibalization |
| [data/pages-indexing-reasons.csv](data/pages-indexing-reasons.csv) | Pages report: why pages are not indexed | audit, indexing |
| [data/not-indexed-urls.csv](data/not-indexed-urls.csv) | The example URLs of each reason | audit, clicks drop, cannibalization, indexing |
| [data/sitemaps.csv](data/sitemaps.csv) | Submitted sitemaps and their status | audit, indexing |
| [data/sitemap-urls.csv](data/sitemap-urls.csv) | The URLs listed in each sitemap | audit, indexing |

To try a skill, attach the files from its row and ask the question from the top of its real run. Compare your answer with the run.

## Real runs

Codex ran all five skills on the sample exports on 2026-12-01 and used Python for the calculations. The runs used no live connector. [Run notes](../tests/runs.md) · [Reference calculations](../tests/expected.py)

| Skill | Real run | What it found |
|---|---|---|
| `gsc-audit` | [real-run-audit.md](real-run-audit.md) | Clicks fell 18.7% over 28 days. Four old blog URLs reported as 404 lost 3,500 clicks. |
| `gsc-traffic-drop` | [real-run-traffic-drop.md](real-run-traffic-drop.md) | Clicks fell 26.7% below the weekday baseline from 5 Nov. Missing redirects are the leading explanation. |
| `gsc-quick-wins` | [real-run-quick-wins.md](real-run-quick-wins.md) | Three low-CTR queries and four queries in striking distance |
| `gsc-cannibalization` | [real-run-cannibalization.md](real-run-cannibalization.md) | Two queries split between pages, with about 700 clicks at stake |
| `gsc-indexing-check` | [real-run-indexing-check.md](real-run-indexing-check.md) | Five sitemap URLs need immediate attention. Two new articles need follow-up. |
