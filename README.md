# Atomic AGI

Atomic AGI is an SEO and AI search optimization platform. Connect your Atomic projects through MCP to research keywords, analyze visibility and citations, and turn technical audit findings into a prioritized backlog. The included skills also help you plan and draft content, improve existing pages and workflows, and prepare monthly reports.

Built by Omnius, a B2B SEO and AI search optimization agency for SaaS, Fintech, and AI.

## Account requirements

Atomic AGI requires a project on Starter or higher. Claude connects to Atomic through OAuth. The permissions of the connected Atomic account determine which projects and data are available.

## Skills

| Skill | Use it to |
| --- | --- |
| Keyword research | Build search-intent clusters and check existing pages for overlap. |
| AI search visibility | Analyze tracked mentions, citations, competitors, and sentiment. |
| SEO audit triage | Prioritize saved technical SEO findings and identify affected pages. |
| Content opportunities | Rank new content, refreshes, consolidation, and internal links. |
| Monthly content planning | Build a calendar around search evidence and existing commitments. |
| Article creation | Research and write a brand-aligned article, then save it as a draft when requested. |
| Saved content refresh | Update a selected Atomic article version and verify the saved changes. |
| Live page optimization | Audit a WordPress or Webflow page and verify requested changes in the CMS. |
| Content workflow setup | Design or configure an Atomic workflow and validate its mappings. |
| Content feedback | Identify and update the workflow settings responsible for recurring editorial issues. |
| Monthly reporting | Compare SEO and AI search results and verify the evidence behind the report. |

## Try a request

- “Research keywords for my Atomic project. Check my existing pages and suggest six topics grouped by search intent.”
- “Summarize Atomic AI search visibility for the last completed month. Compare the same engines with the preceding month.”
- “Review my latest completed Atomic SEO audit and prioritize fixes by impact and affected pages.”
- “Prepare an SEO and AI visibility report for last month. Keep it private and show the dates used for each comparison.”

The plugin uses Atomic’s hosted MCP server. Tool requests send the project context and arguments needed for the selected action to Atomic. Creating or updating records uses the permissions of the connected account. See the [Atomic privacy policy](https://www.atomicagi.com/privacy-policy) and [contact Atomic](https://www.atomicagi.com/contact) for support.

For public research, article and content skills may send search queries or public page URLs to the search or page-reading service used by the client. Atomic MCP routes web search to Exa and page reading to Browserbase through Vercel AI Gateway. When you request a change in a connected CMS such as WordPress or Webflow, Atomic sends the content and fields needed for that change to the selected service.

## License

This repository is available under the [MIT License](LICENSE).

## MCP setup and development

Connect to `https://app.atomicagi.com/api/mcp` through your client's OAuth flow. Sign in to Atomic and approve access. In Claude you can use the plugin or add the endpoint as a custom connector. Other clients can use [mcp.json](mcp.json) and install the shared [skills](skills/) using their supported installation flow. See the [Atomic MCP setup guide](https://docs.atomicagi.com/settings/profile/mcp).

Make all changes on `main` through pull requests. When the Claude package changes, increase the version in `.claude-plugin/plugin.json`. GitHub Actions checks the package on pull requests and publishes it to `release/claude` after merge. Claude Directory tracks that generated branch. Never edit it directly.

The package includes the Claude manifest, `.mcp.json`, Markdown skills and references, the license, and the README above this section. Other client files, registry records and artwork stay on `main`. Run `git fetch origin release/claude:refs/remotes/origin/release/claude` and `python3 .github/claude.py` to check a committed change locally.
