# What to export from Search Console for quick wins

Use the same property, search type and filters for each export. End performance date ranges at least three days before today.

## File 1. Queries, last 28 days against the 28 before

1. Performance > Search results, all four metrics on.
2. Date > Compare. Set two back-to-back 28-day periods ending on the last complete date.
3. Open the **Queries** tab.
4. Export > Download CSV, and use `Queries.csv`.

Expected columns: `Top queries`, then `Last 28 days Clicks`, `Previous 28 days Clicks`, and the same pair for `Impressions`, `CTR` and `Position`. Column names can differ slightly by language; that is fine.

## File 2. Query and page together, last 28 days

Get query and page in the same row using one of these methods.

- **Looker Studio:** create a report with the **Search Console** connector, choose your property and the table **URL Impression**, add a table with the dimensions **Query** and **Landing Page** and the metrics **Url Clicks**, **Impressions**, **URL CTR** and **Average Position**, use the latest 28-day period from the other exports, then export to CSV.
- **One query at a time** (for a short list): in Performance, Query filter > "Exact query", open the **Pages** tab and export. Repeat for the 10 to 20 queries with the most impressions.

Expected columns (rename them if your tool differs): `Query`, `Page`, `Clicks`, `Impressions`, `CTR`, `Position`.

## File 3. Titles and descriptions

For each shortlisted page, copy the title and meta description from your CMS (SEO fields of the page), or open the page, view its source and copy the `<title>` and `<meta name="description">` text.

## Privacy

Remove personal details from search queries and URL parameters before uploading. Keep parameters that matter to the check.
