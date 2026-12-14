# Beginner and Normal · decision brief

## Current checkpoint · financial intuition

Beginner explanations provide the completed interpretation. Every calculation, comparison and business implication is supplied for the reader. This supersedes earlier recommendations for exercises or learner testing.

**[Open the eight updated reports](v3/index.html)** · [Updated specification, research, results and roadmap](checkpoint.md)

Select research scope independently of reading mode. Initial reviews explain the business in depth for both audiences. Updates focus on change and follow-ups supply only the context the question needs. Default to Beginner, include the relevant glossary and quick definitions, and retain the source index at the end. Normal omits lessons and terminology aids unless explicitly requested. The new specification supersedes the original section map, tests and rollout plan below where they differ. Only the original direction has been approved. Production work is pending review.

## Original checkpoint · archived comparison

[Open the six reports and matched screenshots](index.html) · [Baseline inventory](baseline.md) · [Audience research and sources](audiences.md) · [Teaching material audit](lessons.md)

**Recommendation.** Choose the mode in the request. Default to Beginner for new research to preserve the current teaching promise. Keep an existing report’s mode on a follow-up unless asked to change it. Honour an explicit preference for concise expert analysis or a step-by-step explanation. “Latest” changes the evidence date. “Convert” alone preserves it. Use both when requested. Leave ordinary answers and the existing save policy alone.

## What to compare

These are historical earnings reviews with FY2024 context. Dates refer to each company’s fiscal calendar. The original outlooks illustrate what was known then. No current prices, valuations, trade calls or retrospective forecasts. The common period allows a controlled demonstration across three business models. It does not make their ratios interchangeable.

| Question | Beginner | Normal | Inputs |
| --- | --- | --- | --- |
| Did Meta’s operating cash weaken when free cash flow fell sequentially? | [HTML](meta-beginner.html) · [MD](meta-beginner.md) | [HTML](meta-normal.html) · [MD](meta-normal.md) | [Batch](meta-calc.json) |
| Why do AMD’s two profit measures tell different stories? | [HTML](amd-beginner.html) · [MD](amd-beginner.md) | [HTML](amd-normal.html) · [MD](amd-normal.md) | [Batch](amd-calc.json) |
| How much of SoFi’s profit increase might recur? | [HTML](sofi-beginner.html) · [MD](sofi-beginner.md) | [HTML](sofi-normal.html) · [MD](sofi-normal.md) | [Batch](sofi-calc.json) |

Start with Meta’s Worked examples. The same waterfall quantifies the change in both. Beginner then follows one server through the statements. Normal moves to the durability of the margin. For AMD the recurring nature of exclusions stays visible. For SoFi both modes question the effect of loan sales on reported credit trends. The [Meta](https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx), [AMD](https://ir.amd.com/news-events/press-releases/detail/1236/amd-reports-fourth-quarter-and-full-year-2024-financial-results) and [SoFi](https://www.sec.gov/Archives/edgar/data/1818874/000181887425000006/q42024earningsrelease.htm) disclosures are linked beside claims within the prototypes. Comparable historical analyst snapshots were not verified. Keep this gap explicit.

## Mode contract and section map

Write the complete Normal analysis first. A reader should be able to challenge its causal explanation using the cited evidence. Beginner includes exactly that analysis and teaches how to reproduce and question selected findings. Avoid rewriting the same definition in later sections. One or two substantial examples and a few short prompts are a starting hypothesis. Only include an explanation if it changes what a reader can independently check.

| Position | Shared material, sufficient for Normal | Added in Beginner when relevant |
| --- | --- | --- |
| Masthead and contents | Company, period, date, mode, key development, same anchors | No new navigation or introductory syllabus |
| Business overview or opening update | Payer, product, operating drivers, constraints, competitive position or change since last review | Follow a sale or loan, ask which line should move first |
| Financial performance and subsections | Overview, same reported and adjusted tables, comparative periods, driver magnitudes, quality, balance sheet, cash, charts, source basis, segment or peer caveats | Point to a disclosure column, connect the statements, explain why the metric fits this business |
| Worked example(s) | Preserve heading and position. Show a numerical reconciliation or sensitivity, evidence, implication, rival interpretation and limit. No basic formula tutorial | Show the inputs and operation, then ask the reader to check a denominator, earlier period or alternative explanation |
| Guidance and expectations | Prior range, actuals, changed assumptions, dated comparable estimates or gaps, labelled forecasts | Explain one trap such as mixing GAAP actuals with adjusted expectations |
| Scenarios and subheads | Same causal diagrams, barriers, magnitude if supportable, conditional outcomes and contrary evidence | When useful, ask which link would break first |
| Monitoring | Same falsifiable signals and missing evidence | Direct the reader to one row in the next release |
| Requested comparisons or valuation | Preserve original placement, peer basis, horizon, assumptions, sensitivities and limits | Explain why matching units or a denominator matters. Keep historical price studies separate |
| Sources and source index | Identical shared links, locators, order and unresolved conflicts | Reuse visible locators. Keep any necessary supporting evidence in the shared body |

Sections remain request-dependent. The map is a preservation rule for sections that exist. No filler sections or new mandatory chapter. Use plain language in both. Explain an issuer-specific convention in Normal whenever omitting it would change interpretation.

## Architecture proposed for approval

1. Keep one Codex skill. Add a short routing paragraph to SKILL.md and a concise modes reference loaded as needed. Keep current research, calculation and delivery requirements authoritative. Example routes include AMD Beginner, latest SoFi Normal, Microsoft and Google Beginner with separate comparable periods, and both for one issuer.
2. Open approved official disclosures once per issuer and period. Keep a compact working record of URL, locator, date, fiscal coverage, unit, currency, sign, consolidation scope, GAAP or adjustment basis, reported versus forecast status and missing reason. Resolve conflicts against amended filings. Use Yahoo Finance only within existing limits. Research on education never extends the financial source list.
3. Batch compatible inputs once with the existing calculator, retain precision until display, identify unavailable results and use small deterministic Python for exceptional formulae. Keep source figures separate from calculated values. Never infer a standalone quarter from cumulative values unless periods and definitions reconcile. Recheck timing, seasonality, restatements and pre-release estimate basis. Record management attribution separately from analytical inference. No universal thresholds.
4. Author shared Markdown with all data, comments for graphics, caveats, interpretation and citations. Normal-only requests stop here. For Beginner add titled open [!LEARN] blocks in place. No unique analytical charts, headings, figures required for the thesis or sole sources inside lessons. For both, derive the two files from one authoring pass with bounded optional insertions and compare the shared content. No need to save a third report or build a new data service.
5. Render each requested Markdown file with the existing script and CSS into an unused dated company/period/mode stem, checking both extensions and using exclusive creation. Keep previous files. A second output adds rendering and text, with no duplicate retrieval or calculation pass. Normal Markdown contains zero hidden lesson text.
6. For conversion, prefer the sibling Markdown. Audit the entire old report including lessons, quotes and unmarked explanatory prose. Move unique analysis, evidence and caveats into shared paragraphs before trimming tutorials. In the synthetic example retain the four-point change and unknown price/mix/cost attribution. If only HTML exists, reconstruct from visible content, source index and tables, reconcile chart labels and ask for missing evidence only where necessary. Preserve dates, mark unverifiable items and never silently refresh. Check unsupported examples against original disclosures and calculate only missing or changed figures. Save a new revision. No bulk migration.

**Why this approach.** Two separately prompted reports can drift on causes and caveats. An HTML switch alone leaves verbose Markdown and adds state to a script-free document. Blind quote deletion loses content in the original fixture. Reusing native disclosure controls retains offline and print behaviour at the cost of a longer initial scroll. A single-mode recipient needs the other file to change modes. Separate files are easier to check and share. A persistent financial schema is a future option if retrieval costs justify its maintenance.

## Evaluation at this checkpoint

| Issuer | Approx. words B / N | Approx. Markdown tokens B / N | Lessons B / N | A4 pages B / N |
| --- | ---: | ---: | ---: | ---: |
| Meta | 871 / 677 | 2,262 / 1,946 | 3 / 0 | 4 / 4 |
| AMD | 947 / 747 | 2,234 / 1,926 | 3 / 0 | 5 / 4 |
| SoFi | 993 / 743 | 2,186 / 1,791 | 4 / 0 | 4 / 4 |

Words include numbers and link labels, excluding URLs and directives. Tokens use Markdown characters divided by four, a rough proxy particularly weak for URLs and digits. These figures do not measure research cost. Shared analytical evidence takes priority over a length target.

- Run `python review/verify.py` from the root. It checks the example, synthetic charts and missing data, executes 52 requests across three batches, spot-checks key results, compares paired Markdown and re-renders every file in memory. HTML matches after excluding lesson elements and mode labels, including all source references, navigation, two charts and two flows per pair. The fixture-only removal pattern must never be used as a legacy converter. Authored numbers were transcribed and checked against disclosures and batches. Parity cannot detect an error shared by both versions.
- The repository had no test suite. Chrome checks in [check.cjs](check.cjs) used the available Playwright runtime and installed Chrome without changes to project dependencies. They covered the baseline and six prototypes, valid fragment targets and no page-level overflow at 1366, 390 and 320 CSS pixels. Tables may scroll internally. The gallery shows matched captures and A4 contact sheets generated from Chrome PDFs. A first pass left isolated rows, so the opening Meta and SoFi prompts were shortened. Reinspection showed the tables fit better. AMD still has a table continuation with repeated headings and a longer Beginner printout. Physical devices, other browser engines, assistive technology, closed lessons in print and real users remain untested.
- Manual review focused on unique teaching tasks, shared causal limits and appropriate metrics. Some accounting language remains demanding, particularly deferred tax assets and fair value. Test comprehension before adding more lessons. The screen captures are examples of layout, not evidence of learning.

## Roadmap after approval

1. **Lock the baseline.** Add standard-library tests for the original example, Decimal errors and duplicate IDs, missing fields, unit and sign checks, groups and latest values, all charts and invalid totals, safe links, repeated sources and slug collisions. Render into temporary directories. Hash old reports and test collision failures.
2. **Route and author.** Update the skill and reference only. Exercise explicit, omitted, both, comparison and follow-up requests. Test that a Normal-only request never creates tutorials. Use a small paired-output helper only if repeated runs drift. Require one retrieval set and one batch per comparable input set, instrumented with recorded fixtures.
3. **Validate conversions.** Test mixed legacy lessons, nested charts, sole citations, ordinary quotes, sparse or missing data, HTML-only input, stale estimates and peer mismatches. Require no lost shared values, URLs, headings, scenarios or uncertainties. Test no unsupported conclusions and no blank worked sections. Reject a changed basis or omitted caveat even when headline numbers match.
4. **Review with readers.** Use the same issuers in counterbalanced order. Ask learners to locate figures, reproduce one result, explain a competing interpretation and transfer the method to another period. Ask experienced readers to locate the driver, quantify its effect and identify uncertainty. Record accuracy, time, repeated explanations and confidence separately. Verify keyboard navigation, scrolling, 200% zoom, dark screen, A4 and Letter, open and closed lessons and offline files. Repeat with final paired reports before release.

**Decisions for review.** Keep Beginner as the default? Keep the extra short orientation prompts open, or restrict teaching to one or two worked examples? The recommendation is to keep them open and retain the current UI. If readers skip the first screen, shorten the opening prompt first. No production changes until approval.
