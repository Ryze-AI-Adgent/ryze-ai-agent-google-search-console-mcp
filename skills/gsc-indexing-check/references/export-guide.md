# What to export from Search Console for an indexing check

Use the same property, search type and filters for each export. End performance date ranges at least three days before today.

## File 1. Pages report: why pages are not indexed

1. Search Console > Indexing > Pages.
2. Export (top right) > Download CSV. Use the table of indexing reasons.

Expected columns: `Reason`, `Source`, `Validation`, `Pages`. Note the "Last updated" date shown on the report.

## File 2. Example URLs for each reason

1. In Indexing > Pages, click a reason in the "Why pages aren't indexed" table.
2. Export > Download CSV. The list shows at most 1,000 example URLs per reason.
3. Repeat for each reason except "Alternate page with proper canonical tag" and "Page with redirect", and put the lists in one file with a `Reason` column, or upload them separately.

Expected columns: `URL`, `Reason`, `Last crawled`.

## File 3. Pages, last 28 days against the 28 before

1. Performance > Search results, all four metrics on.
2. Date > Compare. Set two back-to-back 28-day periods ending on the last complete date.
3. Open the **Pages** tab.
4. Export > Download CSV, and use `Pages.csv`.

Expected columns: `Top pages`, then `Last 28 days Clicks`, `Previous 28 days Clicks`, and the same pair for `Impressions`, `CTR` and `Position`. Column names can differ slightly by language; that is fine.

## File 4. Sitemaps

1. Search Console > Indexing > Sitemaps. Copy the "Submitted sitemaps" table into a file or take a screenshot.
   Expected columns: `Sitemap`, `Type`, `Submitted`, `Last read`, `Status`, `Discovered pages`.
2. For the URL lists: open each sitemap file in a browser and copy the addresses, or export them from your CMS or SEO plugin. One file with the columns `Sitemap` and `URL` is easiest.

## Privacy

Remove personal details from search queries and URL parameters before uploading. Keep parameters that matter to the check.
