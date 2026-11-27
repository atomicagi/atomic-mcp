---
name: atomic-monthly-report
description: Prepare an evidence-backed monthly SEO and AI visibility report for an Atomic AGI project, highlighting verified wins, top performers, growing pages and queries, meaningful declines. Use when the user requests a monthly performance report, client results summary, or a report showing what is working.
---

# Atomic monthly report

Lead with what worked and why it matters to this project. Support every headline
with measured results and explain material setbacks. This is a client-facing
results report: omit next-month priorities, recommendations, action plans,
roadmaps, and internal diagnostic tasks unless the user explicitly requests them. Use the connected user's Atomic MCP directly; discover its active namespace
and current tool schemas rather than hardcoding a connector prefix or client IDs.

## Resolve scope and dates

Resolve the project from the user's link or name and `list_projects`. Read its
business goals, audience, target markets, service scope, existing reports, and
connected sources.
Do not copy another client's metrics, categories, report IDs, or assumptions.

Follow the requested reporting period and language. If no period is provided, use
the last completed calendar month and the preceding calendar month as the default
comparison, and state both exact date ranges. Do not silently substitute a rolling
30-day window. Calendar months can have different lengths: label totals as monthly
totals, and show per-day context when that difference materially changes the story.
Use source timezone conventions and the user's timezone where applicable; record
data freshness and incomplete days. Label month-to-date reports as partial and
compare like-for-like elapsed days when appropriate.

Use the requested destination. Save to Atomic when the user asks for a saved
report. Publish only when the user explicitly asks for publication or a public
link. Export, schedule, and send only when the user requests those actions.

## Total Google Search first; non-branded as a supplement

The main Google Search overview and its pages, queries, geography and device
sections include total search traffic (branded and non-branded) by default.
Lead the global summary with these totals. Add a separate clearly labeled
non-branded discovery section and native filtered widget, rather than replacing
the main overview with filtered totals. Follow explicit user scope overrides.

Compare the same scope and filters across both reporting periods. Never compare
one month's total traffic with another month's non-branded traffic. Recalculate
all affected headings, callouts and leading-page/query examples when changing
scope; changing the chart alone is incomplete.

For the supplemental view, discover this project's actual brand, aliases and
domain. Build escaped case-insensitive query exclusions using supported filters;
exclude brand variants, not generic industry phrases. Apply the same filters to
both periods of that view, preserve unrelated filters, and verify native filtered
results. Query-filtered GSC results can omit anonymized queries: do not subtract
visible branded rows or treat total minus filtered traffic as branded traffic.
Keep the main GSC widgets free of brand exclusions. GA4 conversions, referrals
and AI traffic retain their own supported scope.

## Gather current evidence

Use `get_custom_reports` and `get_custom_report_by_id` to inspect relevant earlier
reports and reuse useful structure, not stale values. Inspect templates with
`get_custom_report_templates` if creating an Atomic report. Then fetch both periods
from available project sources, keeping filters and dimensions consistent:

- GSC pages, keywords, countries, and devices: clicks, impressions, CTR, and
  position. Paginate the relevant result sets; document truncated coverage.
- GA4 traffic, conversions/key events, and referrals when exposed by the active
  tools and configured for this project. Use `get_ga4_referrals` for source detail.
- AI visibility: project/prompt stats, selected engines, time series, pages,
  citations, and sentiment where available. Use actual prompt runs for examples.
- Published content and completed work when accessible and relevant to explaining
  outcomes. Separate work completed from performance measured.

Do not reconnect sources, run audits, generate content, or buy additional research
to fill reporting gaps without authorization. Report unavailable sources plainly.
For a saved report, `get_custom_report_widget_results` reads native data for up to
20 widgets per call. Widget-specific dates override fallback dates. Read the
resolved dates and comparison metadata for each result. An empty response or
`comparison.status=unavailable` is not proof of a valid comparison. Use verified built-in trends when their comparison metadata is available. Fetch
explicit previous-period data only when needed to validate an insight or a requested
calendar comparison; keep these verification reads out of the report layout. If
neither source supports the comparison, omit growth claims for that metric. Reading widget results does not verify visual rendering
or public accessibility.

## AI search mentions and off-site results

Show client-relevant external sources from the project's Mentions view in a
“Backlinks and AI search mentions” section. Combine them with verified outreach
placements in one native custom table using the typed setup below. Fetch all
pages of Mentions results; deduplicate source URLs and preserve existing verified
rows. Use this project's evidence, never another client's source list. Sources
from the general Citations view are not necessarily mentions of the client.

Keep AI referral sessions in a separate traffic section with native `ai-search`
widgets. Prompt runs, answer counts, tracked rankings and broad citation-source
performance are internal research. Exclude `ai-prompts` and `ai-citations`
widgets and their narrative sections from client reports unless explicitly
requested. Do not append an “AI mentions and citations” or prompt-tracking
section at the end. On update, remove those existing blocks and revise overview
and AI callouts that still discuss them; retain genuine AI traffic results.

Use one concise callout above the combined table. Distinguish verified outreach
backlinks from AI search mentions; a mention does not confirm a backlink. Describe
off-site results neutrally by publisher, linked content and result type. Keep
acquisition, publication, first-seen, observation and verification dates in the
internal evidence ledger, outside client-facing prose and tables, unless the user
explicitly requests those dates. Avoid timing commentary such as “confirmed live
on”, “verified again on”, “in the [date] snapshot” or “not a new [month] backlink”.
A current Mentions snapshot is not evidence of new reporting-month placements;
use neutral descriptions rather than implying monthly acquisition. Omit an empty
combined section.

Referral domains belong in a Referral traffic section with native `referrals` /
`by-source` data. Visits, backlink prospects and acquired links are distinct
measures. Keep unfulfilled placements and opportunities out of the results table.

## Curated backlink results

For a requested backlink section, read [the backlink review rules](references/backlinks.md)
before selecting rows. Review supplied placement files/exports and available authorized
sources, verify live destination links and exact anchors, reconcile discovery dates,
and record a decision for every candidate in the private evidence ledger. State
actual export/pagination coverage; a headline total is not proof all rows were supplied.

Use a neutral “Backlinks” heading for verified citations discovered in the reporting
month. Discovery is not acquisition: label dates “Backlink detected” and retain the
earliest supported date for the same source/link across tools. An earlier referring-domain
discovery alone does not establish when a specific page/link appeared. Keep older
links out of the monthly discovery selection unless the user requests them.

Reserve “Backlinks secured” and outreach-result claims for projects whose verified
service includes link building and whose evidence establishes fulfilled placements
within the reporting period. Referral sessions, AI mentions, pending offers and
current link presence alone do not establish those claims. Omit an empty backlink
section; explain unavailable evidence privately rather than implying zero results.

Use one short callout describing the selected citations and linked content. Include:
“Links are ordered by estimated SEO value.” Keep Ahrefs/DR definitions, discovery
methodology, publication/outreach caveats and audit details in the private ledger
and handoff, outside the public callout. Do not claim measured SEO gains from selection.

## Typed off-site results tables

The default backlink native `custom-table` has exactly four columns:

- Publisher: Text (`type: "text"`), verified publisher name or domain.
- Source URL: URL (`type: "url"`), clickable source article with favicon.
- Anchor text: Text, exact visible live anchor; selected multiple anchors may be
  separated with semicolons, with all targets retained privately.
- Backlink detected: Text, supported discovery date, for example `21 Oct 2026`.

Sort the complete stored row set by numeric Ahrefs DR descending before pagination;
keep DR as private evidence, without a visible DR column. Put unavailable ratings
last, never substitute Semrush Page AS/Authority Score for DR. Use contextual
relevance to order ties and unknowns. Missing or low DR alone does not justify
removing a relevant verified citation. Do not fabricate missing values.

For a combined table containing AI mentions that lack verified links, retain the
separate three-column format Publisher / Source URL / Type, where Type is Select
(`type: "single-select"`) with `Outreach` / `#93c47d` and
`AI search mention` / `#6fa8dc`. A mention stays a mention until its backlink is
verified. Apply the four-column format above to backlink-only sections; do not
silently merge unverified mentions into them.

Set `pageSize: 10` by default. Pagination changes presentation, never stored rows
or selection. Use stable row/column IDs, `blockType: "custom-table"`, `size: "LARGE"`,
and plain-text cell values. Column shape is `{id, label, type, options?}`; Select
options are `{name, color}` and values exactly match option names. Discover the
active MCP schema before writing; if it lacks typed columns, use the authorized
sheet editor or report the blocker privately. Never invent a backlinks dataSource.

Fresh-read before updating, preserve unrelated blocks and publication settings,
then re-read to verify all selected rows, exact anchors, dates, column types and
stored order. Open the published report to verify clickable sources, hidden DR,
concise callout and next/previous pagination when applicable. Data persistence
alone does not verify rendering.

## Calculate and choose the winning results

Maintain an evidence ledger for each candidate insight: source/tool, project,
metric, page/query/source identity, filters, current dates and value, comparison
dates and value, calculation, coverage limits, and a useful evidence link when
available. Read [the reporting rules](references/reporting-rules.md) for formulas,
missing-data handling, and the prior report pattern.

Distinguish two groups:

1. **Fastest growing:** items with a verified positive change. Prioritize meaningful
   absolute gains and business relevance; include the baseline so tiny-base
   percentage changes cannot dominate the story.
2. **Top performing:** items with the strongest current results. These can be wins
   without being growth wins. Do not imply they improved without comparison data.

Choose about three to five strongest findings when evidence supports that many.
Use fewer if it does not. Good candidates include incremental clicks to a relevant
page, a query moving into a meaningful ranking band, higher conversions with
consistent tracking, increased target-market traffic, or verified client brand mentions on relevant external sources.

Explain what each win means for the client's goal. Avoid celebrating irrelevant
traffic, presenting impressions as visits, or describing visibility as revenue.
Show both current and previous values with the absolute and relative change where
valid. For ranking gains, specify that a lower numeric position is better.
GSC position is a period average, not a guaranteed live rank.

Compare stable AI engine/prompt cohorts where possible; disclose changes in
tracking coverage and run counts. Keep AI referral traffic separate from brand
mentions, citations, and tracked-prompt visibility. Do not aggregate unrelated
source definitions into a single visibility score.

Find material declines as well, including lost pages or queries that disappear
from the current period when the source permits a complete comparison. State
possible explanations as hypotheses unless supported by evidence. A report can
lead with wins while still showing a negative overall trend and its scope.
Never force positive headlines when no meaningful wins are supported.

## Write the report

Use this order, adjusting sections to available evidence:

1. **Global overview:** exact dates and one short summary callout at the top,
   covering the overall results without repeating every section's details.
2. **Analytics sections:** Google Search, content, keywords, audience/referrals,
   and AI results as supported by available evidence. Each section has one
   heading, exactly one concise callout, then its native charts/tables. Consolidate
   its wins, material declines, and necessary caveats into that single callout.
   Do not create a separate What worked section or a stack of callouts per win.
3. **Backlinks and AI search mentions:** include verified off-site results in
   the applicable typed table above. Claim newly secured monthly backlinks only when
   service scope and dated acquisition evidence support them.
4. **End after the last results block (widget or backlink evidence).** Do not
   append a Coverage and method,
   methodology, data-coverage, verification, sources-audit, or technical footer.

Omit empty decorative sections. Keep retrieval dates, row counts, pagination,
sync timestamps, tool discrepancies, aggregation details, and verification logs
in the internal evidence ledger, outside the saved/public report. Omit unavailable
widgets rather than adding an audit appendix. If a limitation changes the meaning
of a result, qualify that claim briefly in its existing section callout or omit
the unsupported claim. Never present an unavailable source as zero. Avoid raw
internal IDs in client-facing prose.

## Native Atomic layout is mandatory

Build saved reports exclusively from native Atomic report blocks, not a Markdown
or HTML document pasted into text. `content` is plain text: never put Markdown
bold markers, pipe tables, HTML, or handmade chart markup into it. Use `text` only
for short prose and `heading-2` for body section headings. The report title is
already rendered by Atomic; do not repeat it in the layout.

Use one global overview Callout at the top, then exactly one Callout per
nonempty analytics section: `blockType: "section"`, `size: "LARGE"`, plain-text
`content`, and a supported `tone`/optional `icon`. Never create a separate callout
for each win, metric, page, query, or caveat. Combine related findings into the
section's one short paragraph, usually 2–4 sentences. Put detailed values in the
native widgets. Use green for supported positive outcomes and blue for mixed or
neutral context. Do not add methodology or coverage text blocks.

Use `blockType: "data"` with current supported dataSource/sourceSection/view
combinations for every chart, metric card, and table. Never recreate a native
table as pipe-delimited text or lists of metric rows. Place the relevant native
widget immediately after its heading and concise explanatory callout rather than
collecting all charts at the end after pages of prose. Avoid duplicate static
metric tables. If native widgets cannot represent a comparison, state the key
verified differences in short callouts and retain the native table for detail.
Verified backlinks and AI search mentions use the typed `custom-table` above; they
must not replace native analytics tables.

All client-facing `data` blocks must use the reporting month's date range.
Current-period native widgets already show previous-period trends: do not add a
second chart/table/card for the previous month, an August baseline, or any other
comparison-only period unless the user explicitly requests a historical view.
For example, a September Google Search section contains its September chart with
built-in trends, never a September chart followed by an August baseline chart.
The same rule applies to pages, keywords, conversions, referrals, and AI widgets.
Previous-period values may appear briefly in the single section callout when
verified; previous-period widgets used during investigation must be removed from
the final saved layout before publication. A difference between native trend
windows and a calendar comparison is handled with a concise clarification,
not an extra baseline widget. Prefer the native trend in prose when verified and
label an explicitly calculated calendar comparison if it differs.

Do not invent unsupported block types or widget comparison controls.

Before saving, remove the entire Backlinks secured section when no monthly
results are confirmed; no heading, callout, placeholder, or missing-evidence
disclaimer may remain. Remove any methodology/coverage footer or internal verification
notes; the report must end with the final results block, including backlink evidence
when applicable. Check every `data` block has the reporting-period dates and remove
previous-period/baseline widgets, including temporary verification blocks. Check
for duplicate widgets with the same source, section, filters, and views.
Count callouts: one global overview plus exactly one per analytics
section and one for the applicable Backlinks secured section, with no standalone
stack of wins. Check that callouts are actual `section` blocks, analytics
tables/charts are actual `data` blocks, backlink evidence follows its supported
layout rules, and no text/callout contains `**`, fenced code, Markdown
table separators, or HTML. After saving, inspect the rendered report: verify
callout backgrounds, native tables/charts, no literal formatting markers, no
repeated page title, and the intended content order. Data verification alone is
not visual verification.

## Save and verify when authorized

For Atomic reports, use the current schemas of `create_custom_report` or
`update_custom_report`. Re-read an existing report immediately before updating
and preserve unrelated configuration. Use supported heading, text, callout, and
data blocks; get valid dataSource/sourceSection/view/filter combinations from the
current tool schema. Trend filters require supported performance sections; do not
apply them to aggregate distribution cards. Apply explicit dates consistently.

After saving, re-read the report and query its widgets. Reconcile the text, dates,
filters, totals, and examples with actual returned results. Remove empty sections
and unsupported callouts. Do not claim a native widget's default comparison is
the desired calendar month unless its data proves that.

## Name the report and its URL

Use a clear report title identifying the project, reporting month, and year.
When authorized to save the report, set its `publicSlug` through
`update_custom_report_publish_settings`; the report title alone does not change
its URL. Use the current tool schema for project/report context and pass a slug,
not a full URL.

This URL check applies to both new reports and edits of existing reports, including
narrow content or backlink updates. Inspect the saved `publicSlug` even when the
report is already published. Replace an automatic UUID/opaque slug with the readable
client-month-year slug; preserve an existing correct readable slug. Changing the
report title does not satisfy this requirement.

Default slug: `<project-name>-<reporting-month>-<year>`, lowercase ASCII with
single hyphens. Use the user-requested naming language for the month and honor
an exact supplied slug. Transliterate accented letters and remove punctuation;
validate against `^[a-z0-9]+(?:-[a-z0-9]+)*$`. Use the month being reported, not
when the report is generated. A September report ending at the October boundary
still uses September in its name. If the period spans several reporting months,
use a descriptive date-range suffix instead of a misleading single month.

For example, a Serbian report for Example Co for September 2026 uses
`example-co-septembar-2026`.

Set the slug when authorized to save the report. Include `isPublished: true`
only when publication is requested. Preserve existing indexing and custom-domain
settings. Read the report back to verify its slug and publication state. If the
slug is in use, identify the existing report and resolve the collision before
updating it or selecting a different slug.

For published reports, return the exact verified `publicUrl` from Atomic. The
standard route is `/public/reports/<publicSlug>`; a custom domain can change its
host, so do not guess the domain or construct a link from the report ID. For
unpublished reports, return a verified internal editor link when available, or
identify the saved draft and its slug without presenting a prospective public URL
as a usable report link.

For a requested publication, verify that the exact public URL returned by Atomic
loads the intended report, title, and period. If publication or rendering fails,
report the specific blocker and link to the saved report when possible. PDF
export may require publication. Confirm the intended visibility before exporting
if the requested report is private or in draft.

In the final response, provide the draft or saved report link, date ranges,
important coverage limitations, and the actual state: drafted, saved, published,
or exported. Distinguish verified data from unverified rendering.
