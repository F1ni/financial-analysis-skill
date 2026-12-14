# Review 03 · Financial intuition through company research

[Interactive gallery](v3/index.html) · [Baseline audit](baseline.md) · [Earlier research](audiences.md) · [Teaching material review](lessons.md)

**Decision requested.** Retain the approved modes and existing UI. Add an independent scope choice, native quick definitions and an alphabetical glossary. Default to Beginner. An explicit glossary request in Normal enables the glossary and quick lookups without adding lessons. A request for just a glossary can return the list. Preserve the current rules for when to save work.

## Reading experience

The skill does all research, verification, comparisons and arithmetic. Beginner readers can understand the main result in a single reading. A LEARN block explains a company-specific consequence in plain language. It can connect a reported change to its driver, scale, timing, downside and limits. Select the connections that matter. A fixed checklist would make the report repetitive.

Every illustration is worked out before publication. A per-$100 comparison distinguishes operating profit from cash. Present history on the same basis and use peers only if definitions, periods and business mix support a comparison. No new peer benchmark was established for these historical examples. A formula is optional reference material. No exercises, quiz questions, requests to consult filings, manual calculation, external reading or unfinished reasoning. Source links are for optional verification. Monitoring bullets state what a future development would imply.

[Insight text](insights.md) contains 13 distinct explanations across 15 placements. The two AMD reports reuse the same explanations for the same quarter. The review generator reads the frozen previous body, applies [shared commentary revisions](commentary.json) and supplies the new insights. These fixture edits are not a general conversion algorithm.

## Read the reports

These use the original historical quarter to isolate the effect of scope and mode. No current AMD assessment or new consensus estimates are implied. The initial research draws on the [FY2024 AMD 10-K](https://www.sec.gov/Archives/edgar/data/2488/000000248825000012/amd-20241228.htm), [Q4 release](https://ir.amd.com/news-events/press-releases/detail/1236/amd-reports-fourth-quarter-and-full-year-2024-financial-results) and prior guidance. All business and accounting claims use the existing source policy.

| Scope | Beginner | Normal | Reading focus |
| --- | --- | --- | --- |
| AMD initial | [HTML](v3/amd-initial-beginner.html) · [Markdown](v3/amd-initial-beginner.md) | [HTML](v3/amd-initial-normal.html) · [Markdown](v3/amd-initial-normal.md) | Why Embedded earned more than Client on roughly half the sales. |
| AMD update | [HTML](v3/amd-beginner.html) · [Markdown](v3/amd-beginner.md) | [HTML](v3/amd-normal.html) · [Markdown](v3/amd-normal.md) | The effect of employee shares on adjusted profit. |
| Meta update | [HTML](v3/meta-beginner.html) · [Markdown](v3/meta-beginner.md) | [HTML](v3/meta-normal.html) · [Markdown](v3/meta-normal.md) | Why operating cash rose while free cash flow fell. |
| SoFi update | [HTML](v3/sofi-beginner.html) · [Markdown](v3/sofi-beginner.md) | [HTML](v3/sofi-normal.html) · [Markdown](v3/sofi-normal.md) | Why the profit increase would be difficult to repeat. |

## Scope comes first

[The CFA Institute framework](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/company-analysis-past-and-present) links the business model to pricing power, cost behaviour, financing, working capital and investment. The [SEC filing guide](https://www.investor.gov/introduction-investing/getting-started/researching-investments/how-read-10-k) helps locate that evidence. These support the following editorial tests. The exact depth and choice of diagrams are design judgments.

1. **Initial review.** Assume no company familiarity. Establish the customer’s problem, how each material product solves it, who uses it, who chooses and pays, how orders become revenue and cash, and what could interrupt the process. Map distribution and suppliers. Compare segment sales, economics and centrally booked costs. Identify competitors, alternatives including in-house production, switching costs, evidence of durable advantage and a way to challenge it. Cover structural shifts, capacity, regulation, growth opportunities and operating signals where material.
2. **Earnings update.** Reuse reliable background, refresh facts affected by new evidence, and explain changes in demand, mix, costs, investment and expectations. Expand when a new segment, acquisition or accounting change alters the business. A reader requesting an introduction alongside results receives initial scope.
3. **Targeted question.** Supply only the necessary business context. For example, a question about why Gaming orders fell needs the console production cycle and customer purchasing decisions. Preserve the answer’s sources and uncertainty. Do not force a full report or long appendix into an ordinary follow-up.

Additional checks for initial reviews include channel inventory versus end demand, payment terms and revenue recognition, bargaining power, buyer concentration, commitments before orders, repeat purchases, capital allocation and dilution. Check sector-specific dependencies and competitive claims against actual disclosures. Label management assertions and distinguish a design announcement from realised revenue. Use a peer comparison only on defensible denominators. No target length.

## Section contract

| Existing position | Shared in both modes | Beginner addition |
| --- | --- | --- |
| Masthead and contents | Issuer, scope, period, research date, mode and existing navigation | One sentence on lookup and glossary navigation |
| Business overview | Scope rules above. For AMD, four buying decisions, a manufacturing flow, annual segment table, revenue donut, profit reconciliation, competitors and structural risks | Explain unfamiliar industry terms. Explain when demand leads to new orders and how sales mix affects profit. |
| Financial performance | Same comparisons, overview, charts, statement links, cash drivers and risks. Full AMD adds annual performance, cash bridge, debt, purchase obligations and dilution. | Explain how the verified statement figures fit together. |
| Worked examples | Preserve numerical reconciliations and what changes the interpretation. | Explain the completed example, its practical effect and any misleading interpretation. |
| Guidance, scenarios and signals | Preserve guidance basis, unavailable comparisons, scenario diagrams, counterevidence and monitoring questions. | Define terminology as needed, without restating the thesis. |
| Financial glossary | Optional in Normal | Default after signals and before the source index. Full definitions remain visible in Markdown and print. |
| Sources | Same citations, labels, URLs, order, qualifiers and source index | No changes to evidence for shared claims. |

**Boundary.** Quick lookup answers what a term means. The glossary adds a formula or warning when useful. An insight explains how the figures interact and what that means for this company. Any fact required to interpret the conclusion belongs in shared content. For example, the [SoFi lending table](https://www.sec.gov/Archives/edgar/data/1818874/000181887425000006/q42024earningsrelease.htm) uses net revenue for contribution margin and adjusted net revenue for the adjusted version. Both reports now preserve that distinction. [Meta’s calculation](https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx) includes lease principal. The [SEC’s non-GAAP guidance](https://www.sec.gov/rules-regulations/staff-guidance/corporation-finance-interpretations/non-gaap-financial-measures) warns against assuming uniform free cash flow definitions.

## Design research and trade-offs

[W3C guidance on unusual words](https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html) describes first-use definitions and glossaries. [MDN’s popover guide](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using) documents declarative controls, dismissal and keyboard focus. Neither establishes that any particular marker density improves investor comprehension.

- A hover tooltip excludes some touch and keyboard readers. A glossary-only link interrupts reading. Use a native button with a fine dotted underline, a short nonmodal panel at the bottom, a visible Close button and Escape or outside dismissal. The fixed location avoids edge clipping. It can temporarily cover nearby text. No scripts, remote fonts or network calls. Older browsers get direct glossary anchors. Use browser Back to return from a jump.
- Prefer the first meaningful prose instance, then table labels and lesson text. Match longer expressions first and cap annotations per passage. Avoid links, duplicate chart labels, overview cards, headings, source labels and controls. In dense passages favour rare terms. A single mark limits clutter but can be missed on a later reading. The contents and browser Find remain available.
- Alphabetical, expanded entries work with Find, assistive reading and printing. At 30 entries the prototype adds initial-letter links. Categories would require readers to classify an unknown concept. A custom search would require additional logic. Collapsing every definition would add dozens of controls. Test the threshold with readers before standardising it.
- The first print pass left a source by itself on the last AMD page. Compact term-and-definition lines and keeping lessons together reduced the initial Beginner report from 16 to 14 pages in the prior prototype. The revised, expanded text takes 15 pages. The body typography, palette, existing charts and navigation remain intact.

## Implementation proposal

[Review renderer](prototype.py) · [Experimental styles](glossary.css) · [Financial terms](finance.json) · [Industry terms](industry.json) · [Additional terms](additional.json)

The 95 review records contain a canonical title, aliases, short meaning, optional detail, source and optional scope. Consolidate the small supplemental file into the other lists for production. Use a standard-library local lookup. Load only ambiguous terms or new company language into the authoring context. Check educational references against their intended accounting basis. The [SEC statement guide](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements), [Federal Reserve charge-off material](https://www.federalreserve.gov/releases/Chargeoff/default.htm), [Meta filing](https://www.sec.gov/Archives/edgar/data/1326801/000132680125000017/meta-20241231.htm) and issuer disclosures inform these records. Educational references never replace the approved evidence for company results.

1. Reuse one verified set of source rows, deterministic calculations and analysis. Keep the current format and calculator unchanged. Normal-only jobs can skip glossary work entirely.
2. Apply independent choices for scope, mode and glossary. Match scoped aliases on eligible text, resolve overlapping phrases, preserve printed spellings and collect one entry per concept. Allow reviewed issuer-specific overrides and exclusions. Never infer a ratio formula from a label alone. Examples include operating versus manufacturing yield, or restructuring tax benefits versus restructuring charges. Newly encountered company terminology needs review before insertion.
3. Save the selected definitions as readable Markdown alongside the analysis. Use the same selected records for quick definitions and HTML. Production should render from the saved Markdown snapshot with stable identifiers so dictionary edits never silently change an archived report. Insert controls while rendering eligible text nodes. The experiment uses known generated markup and a fixed company-to-scope map. It is limited to these fixtures. Avoid promoting that code directly.
4. Keep native controls, semantic definition lists, visible focus, unique anchors and direct fallback links. Preserve CSP and no dependencies. Normal with explicit glossary uses the Normal body and the same lookup layer. Conversions retain source dates and essential interpretations. Audit old lessons and unmarked prose before removing education. No bulk rewrites.

## Evaluation

| Pair | Terms and marks | Approx. words B / N | Approx. Markdown tokens B / N | A4 pages B / N |
| --- | ---: | ---: | ---: | ---: |
| AMD initial | 58 | 5,239 / 3,228 | 10,157 / 6,926 | 15 / 10 |
| AMD update | 29 | 1,892 / 782 | 3,790 / 1,992 | 7 / 4 |
| Meta update | 20 | 1,591 / 730 | 3,376 / 2,023 | 6 / 4 |
| SoFi update | 35 | 2,142 / 794 | 3,998 / 1,870 | 7 / 4 |

Counts include tables and glossary. Words exclude directives and URLs. Characters divided by four approximate output tokens, not research cost. Local insertion avoids regenerating standard explanations. The full AMD Normal opening through its business overview has approximately 1,570 words versus 112 in the update, including mastheads and table values. This illustrates scope without imposing a quota.

**Executed checks.** The original [fixture checks](verify.py) passed. [Updated offline checks](evaluate.py) exercised 89 calculator requests in five batches, including [segment](business-calc.json) and [annual](annual-calc.json) inputs. Verified identical shared Markdown after removing lessons, mode labels and glossary, unchanged source index and citations within pairs, rendering consistency, required sector terms, absence of unused EBITDA, alias deduplication, and explicit Normal glossary in memory. The [Chrome checks](inspect.cjs) compared shared visible analysis, validated anchors and definitions, exercised keys, touch and Close on selected terms at 1366, 390 and 320 CSS pixels offline, and checked A4 output with a popover open and lessons collapsed. PDF text checks found all glossary titles and lesson openings. The [gallery](v3/index.html) includes captures. In the previous iteration, a forced CSS fallback in Chrome reached the correct glossary target in each report.

**Reading assessment.** All 15 blocks passed the no-prompt check. In the full AMD report the segment comparison explains both profit per $100 and the effect of central costs. In Meta the sequential cash discussion separates working capital timing from actual investment growth. SoFi distinguishes tax benefits from operating improvement and a loan sale from better repayment. The monitoring lists now describe conditional implications. The review compared all prior financial tables, directives, links and main sections, and rechecked the derived illustrations in Python. Those checks support self-contained reading. They do not measure reader comprehension.

**Limits.** The checks do not certify financial truth or accessibility. The same transcription error could exist in both modes. Editorial review found a misleading broad match on “restructuring” and removed it. The registry is a starting vocabulary, not an audited accounting standard. Some terms may remain unfamiliar. The 58 initial-report markers are spread over a long report but still add keyboard stops. No real reader study, screen reader session, physical phone, Safari or Firefox test was performed. A4 pagination varies by browser.

## Rollout after approval

1. Lock historical examples, conversion fixtures and collision protections. Add scope routing and tests for initial, update, comparison and follow-up prompts in either mode.
2. Validate definitions, source locators, alias collisions, spelling variants, issuer overrides, false positives and missed terminology. Add deterministic selection and Markdown snapshots. Require zero unintended company-specific definitions in other industries.
3. Integrate controls in the renderer behind glossary presence. Check fragment collisions, legacy output, scripts disabled, keyboard order, screen readers, touch targets, zoom, narrow tables, print and fallback. Test Normal opt-in and Beginner opt-out.
4. Evaluate the writing through an offline editorial review. Each important result should be understandable without following a link, doing arithmetic or looking up external material. Flag missing causes, unexplained jargon, incomplete examples, instructions disguised as questions and unsupported judgments. In optional usability sessions collect friction reports during ordinary reading, without tests or graded tasks.
5. Re-run historical and new pairs, verify source and calculation reuse, compare all shared material, test old-file preservation, update usage documentation and review the final outputs. No production work is included in this checkpoint.
