# Allowed links

Checked: each Google page below was opened from the build session on 2026-12-01 and its title matched the topic. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for Performance report"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Search Console: Performance report (the newest data can be preliminary; chart and table totals can differ) | https://support.google.com/webmasters/answer/7576553 | `SKILL.md` Step 4 B, Step 3 |
| Search Console: what impressions, position and clicks mean (position 1 is the top; average over all impressions) | https://support.google.com/webmasters/answer/7042828 | `SKILL.md` Step 4 D |
| Search Console: Page indexing report (reasons; example URLs limited to 1,000 rows) | https://support.google.com/webmasters/answer/7440203 | `SKILL.md` Step 4 C |
| Search Console: URL Inspection tool | https://support.google.com/webmasters/answer/9012289 | `SKILL.md` Step 4 C |
| Search Console: Sitemaps report | https://support.google.com/webmasters/answer/7451001 | `SKILL.md` Step 4 F |
| Google Search Central: canonical URLs (rel="canonical" and other methods) | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls | `SKILL.md` Step 4 E |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Google Analytics skills (visits and sales by landing page) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp | `SKILL.md` Sibling skills |

The sibling skills `gsc-traffic-drop`, `gsc-quick-wins`, `gsc-cannibalization`, `gsc-indexing-check` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_gsc_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_gsc_audit` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_gsc_audit` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_gsc_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_gsc_audit` |
