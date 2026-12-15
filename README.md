# Atomic AGI

Use Claude with your Atomic AGI project to see where your brand appears in AI answers, find pages losing search traffic, and decide what to fix or write next. The plugin includes 11 skills for SEO and AI search optimization, from keyword research to monthly reporting.

Built by Omnius, a B2B SEO and AI search optimization agency for SaaS, Fintech, and AI.

## Account requirements

You need access to an Atomic AGI project on Starter or higher. Claude connects to Atomic through OAuth. Your Atomic permissions determine which projects you can see and which actions you can take. Some requests also need a connected data source, such as Google Search Console, WordPress, or Webflow.

## What you can ask Claude

These screenshots show the project data in Atomic AGI behind each example. Replace the brand names and dates with your own.

### Where are we least visible in AI answers?

> Compare our visibility across Claude, ChatGPT, Gemini, and Perplexity over the last three months. Which engine mentions us least often? Show three tracked prompts where a competitor appears and we don’t.

![Atomic AGI visibility trends by AI engine, with average position and citation share](assets/ai-visibility.png)

### Which competitors earn more citations?

> Compare our brand with Semrush and Ahrefs across the same tracked prompts. Rank the three brands by visibility and then by citations. Where do the rankings differ?

![Competitor comparison showing how often each brand appears and how many citations it receives](assets/competitors.png)

### What shapes our brand reputation?

> Which two objections come up most often in AI answers about our brand? Quote an example of each, link the supporting sources where available, and flag claims we should verify.

![Brand objections ranked by score, including pricing, setup effort, and integrations](assets/reputation.png)

### What should engineering fix first?

> Review our latest completed SEO audit. Group recurring errors by root cause and give me the three highest-priority fixes. Include example URLs and a way to verify each fix.

![Technical SEO audit showing site health, errors, warnings, and previous crawls](assets/seo-audit.png)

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

## From research to a draft

> Use last month’s Google Search Console data to find five queries with high impressions and few clicks. Group them by intent and check whether an existing page already covers each group.

> For the strongest opportunity, recommend a new article or a refresh. Explain the choice, outline the page, and suggest three internal links from existing articles.

> Write the article from that outline and save it as a draft in Atomic AGI. Leave the live site unchanged.

## Data and permissions

The plugin uses Atomic’s hosted MCP server. Tool requests send the project context and arguments needed for the selected action to Atomic. Creating or updating records uses the permissions of the connected account. See the [Atomic privacy policy](https://www.atomicagi.com/privacy-policy) and [contact Atomic](https://www.atomicagi.com/contact) for support.

For public research, article and content skills may send search queries or public page URLs to the search or page-reading service used by the client. Atomic MCP routes web search to Exa and page reading to Browserbase through Vercel AI Gateway. When you request a change in a connected CMS such as WordPress or Webflow, Atomic sends the content and fields needed for that change to the selected service.

## License

This repository is available under the [MIT License](LICENSE).
