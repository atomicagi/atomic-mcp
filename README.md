# Atomic AGI

Atomic AGI is an SEO and AI search optimization platform. Connect your Atomic projects through MCP to research keywords, analyze visibility and citations, and turn technical audit findings into a prioritized backlog. The included skills also help you plan and draft content, improve existing pages and workflows, and prepare monthly reports.

Built by Omnius, a B2B SEO and AI search optimization agency for SaaS, Fintech, and AI.

## Connect your Atomic account

You need an Atomic account with access to a project on Starter or higher. The remote MCP endpoint is `https://app.atomicagi.com/api/mcp`. Connect through your client’s OAuth flow, sign in to Atomic, and approve access. Shared projects and connected data sources follow your existing Atomic permissions.

- **Claude:** use the Atomic AGI plugin or add the endpoint as a custom connector. The Claude plugin reads the skills in this repository’s `skills/` folder.
- **Other clients:** use the same endpoint and your client’s supported skill installation flow. The portable connection definition is [mcp.json](mcp.json). See the [Atomic MCP setup guide](https://docs.atomicagi.com/settings/profile/mcp) for client-specific steps.

## Skills

The shared [skills directory](skills/) contains the instruction files and their references.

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
