# Ryze AI connector

This plugin adds the Ryze AI remote MCP server to Claude Code under the name `ryze`.

Ask Claude about your connected Search Console, Google Analytics 4 and ad accounts. A connection can include up to 20 workspaces. The tools available depend on which platforms you connected in those workspaces.

## Install

Add this repository's marketplace, then enter this command at the Claude Code prompt.

```
/plugin install ryze-connector@google-search-console-mcp
```

In Claude.ai or Claude Desktop, add the Ryze URL as a custom web connector under **Customize > Connectors**, then select and authorize the relevant Ryze workspace. See the provider's setup steps. [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=connector_readme_claude)

Start a new chat after connecting. Reload the connector after adding a platform if its tools are missing.

The local check covered the Claude Code skills plugin and sample CSV reports. It did not cover hosted authorization, live reads or account actions.

## Permissions

The skills use read tools for performance, indexing, URL Inspection and sitemap status. If a matching write tool and permission are available, the only supported write workflow is to submit or remove one sitemap after you confirm the exact action and URL. In Claude, set Ryze write and delete tools to Needs approval. [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-search-console-mcp&utm_content=connector_readme_permissions)

To remove the plugin, run `/plugin uninstall ryze-connector@google-search-console-mcp`.
