# What to export from Search Console for a traffic drop check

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

## File 4. Indexing evidence for the pages that lost clicks

In Indexing > Pages, open a relevant reason and export its example URLs. Include the reason with each row. For a few pages, you can also paste the status, reason and last crawl date from URL Inspection.

## File 5. GA4 organic landing pages (optional)

In GA4, open the Landing page report. Filter the session channel to Organic Search and use the same periods as the Search Console reports. Export landing page, sessions and total revenue for both periods.

## Privacy

Remove personal details from search queries and URL parameters before uploading. Keep parameters that matter to the check.
