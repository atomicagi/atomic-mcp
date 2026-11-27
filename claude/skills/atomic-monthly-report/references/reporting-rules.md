# Reporting rules and reusable pattern

## Calculations

- Absolute change: current minus previous.
- Relative change: `(current - previous) / previous * 100` when previous is
  positive. Show the raw baseline and change alongside it.
- A zero baseline means relative growth is undefined. Show “from 0 to X” with
  the absolute gain. Call it newly observed in this period unless history proves
  it is new; do not invent +100% or infinite growth.
- CTR, share, and visibility percentages: express subtraction in percentage
  points. For example, 2% to 3% is +1 percentage point. A separately labeled
  relative change is +50%; do not confuse the two.
- Ranking improvement: previous position minus current position. Report the
  before/after values; lower position numbers are better.
- Calculate aggregate CTR from total clicks / total impressions when matching
  source totals are available. Do not average row CTRs or average positions
  without the source's supported weighting and coverage.
- Grouped keyword/page results can be truncated or anonymized. Use source totals
  for overall performance when provided; do not imply the displayed rows are
  complete totals.

## Missing data

Missing, disconnected, unsupported, failed, and not-yet-synced values are not
zero. Use “Unavailable” with a short reason. Never render `N/A%` or infer stable
performance from missing values. A missing comparison period means growth,
decline, and stability cannot be determined. Current top performers can still
be shown with their current values.

For two positive baseline items, favor meaningful absolute contribution over a
huge percentage on a tiny base. For instance, a gain from 500 to 650 clicks may
matter more than a gain from 1 to 4. These are explanatory examples, not client
data or universal thresholds. Use the project's goals to judge significance.

## Prior Atomic report pattern

Use one global overview at the top and exactly one concise callout per analytics
section, followed by its live performance tables/charts. Consolidate multiple
wins and material caveats into that section callout; never stack one per win. Empty keyword sections were removed
rather than padded with narrative; referral growth claims were supported with a
live source table. Atomic's existing monthly email layout also separates fastest
growing results from current top performers and uses a Data Highlights section
to substantiate the headline insights.

Reuse this pattern across projects. Do not reuse historical client values, IDs,
URLs, or reporting periods as defaults. Keep the strongest wins prominent while
disclosing overall declines and unavailable comparisons. Source-driven findings
take precedence over a fixed number of cards or sections.

## Current-period widgets only

Show only the reporting month in native widgets; their built-in trends provide
the previous-period comparison. Never add duplicate previous-month baseline
charts or tables unless explicitly requested. Historical reads are verification
evidence, not extra report blocks. Remove temporary baseline widgets before
publishing and check all final widget dates against the reporting period.

## No client-facing audit footer

Do not append Coverage and method, methodology, data coverage, verification logs,
row counts, sync details, or tool/aggregation diagnostics to the report. Retain
these in the internal evidence ledger. End with the final results block (widget
or applicable backlink evidence). Any
qualification essential to interpreting a result belongs briefly in its existing
section callout; omit unsupported claims.

## Search and off-site scope

GSC reporting defaults to verified non-branded query exclusions, consistently
applied to source reads and supported widgets. Recompute callouts from filtered
results. GA4/AI traffic is not non-branded GSC traffic. Client-relevant AI search mentions
and verified outreach placements share one native typed custom table. Follow
[the off-site and typed-table rules](../SKILL.md#ai-search-mentions-and-off-site-results):
Publisher (Text), Source URL (URL with favicon), and Type (Select with distinct
Outreach and AI search mention badges). Keep targets, anchors and dated evidence
in the private ledger. AI mentions do not establish backlinks or monthly
acquisitions. Omit prompt-tracking and general citation-performance sections,
including any appended footer, unless explicitly requested. Preserve AI referral
traffic as its own measured results section. New monthly backlink claims require
verified service scope, live source-to-target links and dated acquisition evidence;
unknown dates are not monthly wins. If neither mentions nor qualifying backlinks
exist, omit the off-site section rather than adding a placeholder.
