# What to export from Search Console for the audit

Use the same property, search type and filters for each export. End performance date ranges at least three days before today.

## File 1. Dates: clicks by day, last 8 full weeks

1. Search Console > Performance > Search results.
2. Date > Custom: the last 8 full weeks (Monday to Sunday). Search type: Web.
3. Turn on all four metrics at the top: **Total clicks**, **Total impressions**, **Average CTR**, **Average position**.
4. Open the **Dates** tab under the chart.
5. Export (top right) > Download CSV. The download holds one file per tab; use `Dates.csv`.

Expected columns: `Date`, `Clicks`, `Impressions`, `CTR`, `Position`. One row per day.

## File 2. Queries, last 28 days against the 28 before

1. Performance > Search results, all four metrics on.
2. Date > Compare. Use the first and last 28 days from the Dates export above.
3. Open the **Queries** tab.
4. Export > Download CSV, and use `Queries.csv`.

Expected columns: `Top queries`, then `Last 28 days Clicks`, `Previous 28 days Clicks`, and the same pair for `Impressions`, `CTR` and `Position`. Column names can differ slightly by language; that is fine.

## File 3. Pages, last 28 days against the 28 before

1. Performance > Search results, all four metrics on.
2. Date > Compare. Use the first and last 28 days from the Dates export above.
3. Open the **Pages** tab.
4. Export > Download CSV, and use `Pages.csv`.

Expected columns: `Top pages`, then `Last 28 days Clicks`, `Previous 28 days Clicks`, and the same pair for `Impressions`, `CTR` and `Position`. Column names can differ slightly by language; that is fine.

## File 4. Query and page together, last 28 days

Get query and page in the same row using one of these methods.

- **Looker Studio:** create a report with the **Search Console** connector, choose your property and the table **URL Impression**, add a table with the dimensions **Query** and **Landing Page** and the metrics **Url Clicks**, **Impressions**, **URL CTR** and **Average Position**, use the latest 28-day period from the other exports, then export to CSV.
- **One query at a time** (for a short list): in Performance, Query filter > "Exact query", open the **Pages** tab and export. Repeat for the 10 to 20 queries with the most impressions.

Expected columns (rename them if your tool differs): `Query`, `Page`, `Clicks`, `Impressions`, `CTR`, `Position`.

## File 5. Pages report: why pages are not indexed

1. Search Console > Indexing > Pages.
2. Export (top right) > Download CSV. Use the table of indexing reasons.

Expected columns: `Reason`, `Source`, `Validation`, `Pages`. Note the "Last updated" date shown on the report.

## File 6. Example URLs for each reason

1. In Indexing > Pages, click a reason in the "Why pages aren't indexed" table.
2. Export > Download CSV. The list shows at most 1,000 example URLs per reason.
3. Repeat for each reason except "Alternate page with proper canonical tag" and "Page with redirect", and put the lists in one file with a `Reason` column, or upload them separately.

Expected columns: `URL`, `Reason`, `Last crawled`.

## File 7. Sitemaps

1. Search Console > Indexing > Sitemaps. Copy the "Submitted sitemaps" table into a file or take a screenshot.
   Expected columns: `Sitemap`, `Type`, `Submitted`, `Last read`, `Status`, `Discovered pages`.
2. For the URL lists: open each sitemap file in a browser and copy the addresses, or export them from your CMS or SEO plugin. One file with the columns `Sitemap` and `URL` is easiest.

## Privacy

Remove personal details from search queries and URL parameters before uploading. Keep parameters that matter to the check.
