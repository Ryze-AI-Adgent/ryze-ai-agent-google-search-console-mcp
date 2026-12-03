<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-search-console-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Google Search Console MCP and Claude Skills</h1>

<p align="center">Use Claude to review Search Console traffic, queries and indexing. Connect live data or start with a CSV export.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#try-the-included-csv">Try the included CSV</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-search-console-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/1e7dca3e-e3f0-4587-9a4c-ccf47ab336a1

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Google Search Console MCP and Claude Skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare traffic and keyword opportunities from exported Search Console data | ✅ | ✅ |
| Find pages competing for the same query in your export | ✅ | ✅ |
| Pull current Search Console clicks and impressions without exporting | ❌ | ✅ |
| Inspect a URL or read sitemap status through the authorized connector | ❌ | ✅ |

These skills review Search Console traffic, queries, and indexing from your exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling reports from a connected Search Console property.

## Overview

Google Search Console data is available through the MCP from [Ryze AI](https://www.get-ryze.ai/). The five MIT-licensed Claude skills cover traffic drops, keyword opportunities, indexing and sitemaps. Connect [Ryze AI](https://www.get-ryze.ai/) to pull data directly or use exports in Claude Code, Claude.ai or Claude Desktop.

**Live reports with [Ryze](https://www.get-ryze.ai/) AI.** Connect Search Console once, then ask Claude for the reports you need. [Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=readme_intro)

## Install

**Unpacked source on Claude Code.** In your terminal, replace the example path with the full path to the unpacked repository:

```text
claude plugin marketplace add "/path/to/unpacked-repository"
claude plugin install google-search-console@google-search-console-mcp
```

Restart Claude Code or enter `/reload-plugins` at the Claude Code prompt. The skills plugin works with exports. Install the hosted MCP connector separately to use live data.

**GitHub marketplace.** When you have access to the GitHub release, enter these commands at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp
/plugin install google-search-console@google-search-console-mcp
```

**Skill ZIP for Claude.ai or Claude Desktop.** If your Claude client supports skill uploads, use one ZIP per skill. Each ZIP contains `SKILL.md`, `LICENSE` and `NOTICE`. The ZIP installs the skill only.

1. Choose the individual release ZIP or build it with `python .github/scripts/pack_skills.py path/to/output` from the unpacked source.
2. In Customize > Skills, upload one ZIP for each skill you want to use.

Start a chat and ask “My Google clicks dropped. What should I export?” Claude lists the files it needs and tells you where to find them.

<details>
<summary>Terminal install and updates</summary>

To install with the skills CLI, run this in your terminal.

```bash
npx skills add Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp -a claude-code
```

To update the Claude Code plugin, run `/plugin marketplace update google-search-console-mcp` in Claude Code, `claude plugin update google-search-console@google-search-console-mcp` in your terminal, then `/reload-plugins` in Claude Code. For the skills CLI, run `npx skills update`. [Changelog](.github/CHANGELOG.md)

</details>

## Try the included CSV

Python 3.9+ is sufficient for this example. Run the command from the root of the unpacked repository:

```text
python skills/gsc-cannibalization/first_run.py skills/gsc-cannibalization/sample.csv
```

For running shoes, /collections/running had 12 clicks and 100 impressions, and /guides/running had eight clicks and 40 impressions. Both URLs passed the 20% screen on 150 available impressions.



[Sample output](examples/offline-first-run.md). Filter branded queries before running. Export a joint query-and-page breakdown with consistent property, search type and filters. Review any flagged pair before deciding whether the pages compete.

## The five skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [gsc-audit](skills/gsc-audit/SKILL.md) | “Audit my Search Console.” | A ranked list of issues across traffic, indexing, keywords and sitemaps |
| [gsc-traffic-drop](skills/gsc-traffic-drop/SKILL.md) | “Why did my Google clicks drop?” | The start date, what drove the loss and how to confirm the likely cause |
| [gsc-quick-wins](skills/gsc-quick-wins/SKILL.md) | “Which queries could get more clicks?” | Queries with low click-through rates or room to rank higher, plus edits and click estimates |
| [gsc-cannibalization](skills/gsc-cannibalization/SKILL.md) | “Are my pages competing for the same query?” | The URLs that share impressions, the likely reason and a fix |
| [gsc-indexing-check](skills/gsc-indexing-check/SKILL.md) | “Why are my pages missing from Google?” | The URLs to check first, the clicks at stake and any sitemap errors |

Each skill uses your site’s data and labels estimates. [Try the included exports and see the recorded runs.](examples/README.md)

## What to export

Use the same property, search type and filters across reports. End the period three days before today to avoid preliminary data. Each skill asks for the files it needs.

| Export | Where to get it |
|---|---|
| Daily clicks, impressions, CTR and position for eight full weeks | Performance > Search results > Dates |
| Queries and pages for the last 28 days and the 28 before | Performance > Search results > Date > Compare, then the Queries and Pages tabs |
| Query and page pairs for the last 28 days | Looker Studio with the Search Console connector, or filter by one query and export its Pages tab |
| Indexing reasons and example URLs | Indexing > Pages, then open each reason you need |
| Submitted sitemaps and status | Indexing > Sitemaps, then copy the table or take a screenshot |

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| Task | On your own | With authorized [Ryze](https://www.get-ryze.ai/) tools |
|---|---|---|
| Get performance data | Export reports for the dates you need | Request available clicks, impressions, queries and pages |
| Match queries to pages | Use Looker Studio or filter one query at a time | Request query-page rows when available |
| Check indexing | Export reasons and inspect key URLs | Request available indexing data and inspect up to 10 priority URLs when inspection is available |
| Check sitemaps | Copy the status table | List sitemaps when the tool is available. If writes are enabled, confirm the exact action and URL before submitting or removing one |
| Run a weekly check | Export new dates each week | Schedule a read-only check where the connector is available |

### Connect [Ryze AI](https://www.get-ryze.ai/)

The optional [Ryze](https://www.get-ryze.ai/) MCP is hosted separately. The local check covered the Claude Code skills plugin and the sample CSV. It did not cover skill uploads to Claude.ai or Claude Desktop, connector authorization, live reads or account actions. The tools you can use depend on the accounts you connect and your workspace permissions. [Ryze](https://www.get-ryze.ai/) documents an active plan or trial for using account tools. [Trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=readme_trial_terms)

- **Claude.ai or Claude Desktop.** In **Customize > Connectors**, add a custom web connector for `https://connector.get-ryze.ai/mcp`. Connect and authorize your [Ryze](https://www.get-ryze.ai/) workspace, then add the relevant account. The [connector guide](connector/README.md) links to the provider's instructions.
- **Claude Code.** Run `claude mcp add --transport http ryze https://connector.get-ryze.ai/mcp` in your terminal. You can also use `/plugin install ryze-connector@google-search-console-mcp` inside Claude Code.

Connect Search Console in [Ryze](https://www.get-ryze.ai/) and start a new chat. If live tools are unavailable, upload your exports. [Connector setup and permissions](connector/README.md)

## Trust

The skills read your exports in Claude. With the connector, [Ryze](https://www.get-ryze.ai/) accesses the Search Console properties you connect. The skills restrict writes to an explicitly confirmed sitemap submission or removal if the connector exposes the corresponding write tool. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=readme_privacy)

## Limits

Google may omit low-volume queries and limit the number of rows it returns. Recent daily data may still change. For a full-site crawl or page speed, use a dedicated tool. See [what we tested](tests/runs.md).

## FAQ

<a name="what-is-the-google-search-console-mcp-server-for-claude"></a>

<details>
<summary>What is the Google Search Console MCP server for Claude?</summary>

[Ryze AI](https://www.get-ryze.ai/) runs the remote server that lets Claude pull Search Console data. This repo includes the connector settings and the skills that turn the data into an audit. [Connect Ryze AI](#connect-ryze-ai)

</details>

<a name="why-did-my-google-clicks-drop"></a>

<details>
<summary>Why did my Google clicks drop?</summary>

Start with `gsc-traffic-drop`. It compares each day with past results for the same weekday, then checks whether the loss came from fewer impressions or a lower click-through rate. Query and page reports show where to look for the cause.

</details>

<a name="how-do-i-find-keyword-cannibalization-in-search-console"></a>

<details>
<summary>How do I find keyword cannibalization in Search Console?</summary>

Use a report with both query and page in each row. `gsc-cannibalization` flags queries where at least two pages each get 20% or more of the recorded impressions. It checks for URL moves and duplicate pages before proposing a fix.

</details>

<a name="what-does-crawled---currently-not-indexed-mean"></a>

<details>
<summary>What does “Crawled - currently not indexed” mean?</summary>

Google crawled the URL and left it out of the index. Start with pages that should appear in search, especially ones that earned clicks or appear in a sitemap. `gsc-indexing-check` shows which URLs to look at first.

</details>

<a name="can-claude-request-indexing-or-change-my-site"></a>

<details>
<summary>Can Claude request indexing or change my site?</summary>

Requests for indexing and website edits stay with you. For sitemaps, submission or removal requires the corresponding write tool, permissions and your confirmation of the exact URL and action.

</details>

<a name="how-do-i-report-a-wrong-result"></a>

<details>
<summary>How do I report a wrong result?</summary>

Open an issue with the skill name, the result and what you expected. Remove personal data and private site details from any export you share. [Report a wrong result](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp/issues/new?template=wrong-result.yml)

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/) maintains these skills. Star the repo, share it with your team or [use the skills with Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=readme_sponsor_connect).

## Contributing

Send a reproducible example with private data removed. [Contributing guide](.github/CONTRIBUTING.md) · [Good first issues](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp/labels/good%20first%20issue)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.
- [Ryze AI - Technical SEO Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills): Claude skills to audit crawl findings, indexing, internal links and Product schema with local examples.
- [Ryze AI - Google Analytics MCP and Google Analytics skill pack for Claude](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp): Claude skills to analyze GA4 acquisition, landing pages and key events from exports or authorized hosted reports.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
