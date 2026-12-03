# Allowed links

Checked: each Google page below was opened from the build session on 2026-12-01 and its title matched the topic. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for Performance report"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Search Console: Page indexing report (reasons; example URLs limited to 1,000 rows) | https://support.google.com/webmasters/answer/7440203 | `SKILL.md` Step 4.1, Step 2 |
| Search Console: URL Inspection tool | https://support.google.com/webmasters/answer/9012289 | `SKILL.md` Step 4.2 |
| Search Console: Sitemaps report | https://support.google.com/webmasters/answer/7451001 | `SKILL.md` Step 4.4 |
| Google Search Central: learn about sitemaps | https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview | `SKILL.md` Step 4.4 |
| Google Search Central: canonical URLs (rel="canonical" and other methods) | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls | `SKILL.md` Step 4.3 |
| Google Search Central: moving URLs (site moves with URL changes, redirects) | https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes | `SKILL.md` Step 4.3 |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Technical SEO skills (site crawl, page speed, Core Web Vitals) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills | `SKILL.md` Step 5, sibling skills |

The sibling skills `gsc-audit`, `gsc-traffic-drop`, `gsc-quick-wins`, `gsc-cannibalization` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_gsc_indexing_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_gsc_indexing_check` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_gsc_indexing_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_gsc_indexing_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_gsc_indexing_check` |
