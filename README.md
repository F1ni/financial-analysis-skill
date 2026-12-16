# Financial Analysis Skill

An evidence-based company research and financial education skill designed to help an individual long-term investor deeply understand a public company — its business model, industry, competitive position, multi-year financial engine, management capital allocation, future prospects, and implied valuation expectations — so they can write meaningful research notes in their own words and build their own investment thesis.

The skill never issues buy/hold/sell recommendations or target prices.

## Use it

Clone this repository and open it as an agent project. The distributable skill lives in `.agents/skills/financial-analysis/`. To use it in another workspace, copy that folder into `.agents/skills/` and start a new session.

## Workflows

Every report is published as **one unified Markdown + standalone HTML pair** with clear, accessible writing by default and pure-CSS controls in the HTML header for **Study aids (ON by default)** and **Warm Light / Dark theme (Warm Light default)**.

| Example prompt | Result |
| --- | --- |
| Research ServiceNow as a long-term investor. | Cohesive ~8–12 min **Company deep dive** covering business model, industry & competition, 3–5 yr financial engine + latest quarter inflections, management & capital allocation, future scenarios, objective valuation context, and open investor debates |
| Update my ServiceNow research for Q4 results. | Focused **Periodic update** highlighting structural changes, financial inflections, execution vs. prior commitments, and updated valuation context |
| Compare ServiceNow and Salesforce on growth durability and SBC dilution. | **Peer comparison** with aligned dates, explicit comparability limits, and verified calculations |
| Explain why SoFi's operating cash flow is negative while GAAP profit is positive. | Concise **Targeted follow-up** grounded in official disclosures |

- **Tiered source policy:** Official filings and regulatory disclosures (Tier 1) are mandatory for all reported financials; competitor filings, earnings call transcripts, and reputable industry research (Tier 2) plus dated market data and established financial journalism (Tier 3) provide balanced competitive, management, and valuation context.
- **Deterministic math:** Derived metrics (`sum`, `average`, `difference`, `product`, `ratio`, `percent`, `growth`, `cagr`) run through `scripts/calculate.py` at 34-digit `Decimal` precision.
- **Offline, zero-JS HTML:** Pure Python 3.10+ stdlib renders self-contained HTML (`Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'`) with warm paper light mode, dark mode toggle, unobtrusive Study Aids toggle (native Popover definitions + collapsed `[!EXPLAIN]` notes + sourced glossary), collapsed `[!DETAIL]` technical reconciliations, inline SVG trend charts, and clean print CSS.

## CLI usage

From the repository root (Python 3.10+ stdlib only):

```powershell
python .agents/skills/financial-analysis/scripts/calculate.py examples/saas-calc.json
python .agents/skills/financial-analysis/scripts/publish.py draft.md --audit --require "working capital"
python .agents/skills/financial-analysis/scripts/publish.py draft.md --scope deep-dive --terms terms.json --out research/company/YYYY-MM-DD-deep-dive
```

To re-render an existing or archived Markdown report directly:

```powershell
python .agents/skills/financial-analysis/scripts/render.py research/<company>/<report>.md
```

## Verification and layout

- [The skill directory](.agents/skills/financial-analysis/) is self-contained for distribution (`SKILL.md`, `references/`, `scripts/`).
- [Methodology](.agents/skills/financial-analysis/references/methodology.md) documents the 7-chapter analytical framework, tiered source policy, and sector lenses.
- [Report format](.agents/skills/financial-analysis/references/report-format.md) documents Markdown blocks (`[!DETAIL]`, `[!EXPLAIN]`, tables, inline SVG charts, flows) and publishing options.
- Run `python -m unittest discover -s tests -v` from the repository root to execute the offline regression suite.
- Optional Chrome/Playwright verification: `node tests/browser.cjs <published-stem>`.

The [MIT license](LICENSE) applies to this repository.
