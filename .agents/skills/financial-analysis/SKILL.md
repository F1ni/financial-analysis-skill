---
name: financial-analysis
description: Research public companies, long-term fundamentals, competitive moats, management capital allocation, valuation expectations, periodic updates, and peer comparisons. Produce clear, evidence-based, single-edition Markdown and standalone HTML reports built for deep investor comprehension and personal note-taking.
---

# Financial Analysis

Help an individual long-term investor genuinely understand a public company — its business model, industry, competitive position, multi-year financial engine, management capital allocation, future prospects, and what the market is pricing in — so the reader can write meaningful notes in their own words and form their own investment thesis.

The measure of success is **how clearly the reader understands the business after reading**, not how many figures are crammed onto the page. Never issue buy, hold, or sell recommendations, target prices, or portfolio allocations.

## 1. Choose the workflow

Resolve the company and reporting period (defaulting to the latest official results when unspecified). Ask only when ambiguity would materially change the research.

- **Company deep dive (`deep-dive`, default for a new company).** One cohesive end-to-end report designed for an **~8–12 minute core read** (roughly 2,000–3,000 core narrative words, expanding only when genuine business complexity requires it). Comprehensive research happens upstream; the published report distills the 3–5 drivers that actually determine the company's long-term economics, placing secondary accounting tables and reconciliations inside collapsed `[!DETAIL]` blocks.
- **Periodic update (`update`).** Reuse prior company context in a brief refresher and focus tightly on what structurally changed since the prior review: demand/moat shifts, financial inflections, capital allocation moves, execution against prior guidance, and updated valuation context (~4–6 min core read).
- **Targeted follow-up (`follow-up`) or Peer comparison (`comparison`).** Answer the specific question or compare peers on aligned dates and accounting bases with enough business context and explicit comparability limits. Save deep dives and requested updates under `research/<company>/`; save ordinary follow-ups and comparisons on request.

Follow [the research methodology](references/methodology.md) for analytical depth, sector lenses, and distillation standards.

## 2. Gather evidence under the tiered source policy

Use a three-tier source hierarchy and trace every material claim to its primary origin:

- **Tier 1 — Mandatory for reported financials and corporate disclosures.** Official company filings (3–5 years of annual reports / 10-K, latest 10-Q, earnings releases, DEF 14A proxy statements, investor day decks) and official regulators (SEC EDGAR or non-US equivalents). Open the underlying disclosure and confirm issuer, reporting period, accounting basis, and release date. If focused retrieval cannot obtain a usable official disclosure for the requested financial period, stop and report the gap.
- **Tier 2 — Competitive, industry, and execution checks.** Competitor filings and disclosures, earnings call transcripts (to test management follow-through against prior commitments), and reputable industry or regulatory research. Do not rely solely on the target company's own 10-K narrative to judge its competitive position.
- **Tier 3 — Supplementary market context and independent perspectives.** Dated market prices and consensus expectations (e.g., Yahoo Finance), established financial and trade journalism, and credible analyst commentary. Never let Tier 3 override Tier 1 financial facts.
- **Excluded sources.** Do not rely on SEO content mills, unverified social media commentary, or AI-generated summaries as evidence.

Clearly separate **verified facts**, **management claims**, **third-party estimates**, and **analytical interpretations**. When credible sources disagree, investigate and explain the discrepancy rather than silently picking one. Link every citation to the **specific filing, press release, or article** — never a bare website homepage.

## 3. Calculate deterministically in Python

Run all derived numbers through [calculate.py](scripts/calculate.py) (`sum`, `average`, `difference`, `product`, `ratio`, `percent`, `growth`, `cagr`) by passing a JSON batch via file or stdin.

- Check units, currencies, fiscal calendars, stock splits, restatements, and GAAP vs. non-GAAP bases before calculating.
- Keep calculations at source precision until display. Express differences between percentages in **percentage points (pp)**.
- Include derived figures only after Python returns them. Mark missing or non-meaningful calculations (e.g., growth from a negative base) as unavailable or use explicitly labelled absolute deltas.

## 4. Write for deep comprehension and natural note-taking

Follow the **7-chapter Initial Deep-Dive arc** defined in [methodology.md](references/methodology.md):

1. **Snapshot & Executive Synthesis** — calm, plain-English identity, 2–3 factual structural realities visible in the filings (no loaded adjectives), and a compact vitals strip.
2. **The Business Model** — open with a **concrete, step-by-step customer walk-through** showing how a real customer uses the product *before* introducing domain acronyms; explain who buys, how money flows, segment mix, what major acquired products actually do (before discussing their financial impact), and the 2–3 operating drivers that move results.
3. **Industry & Competitive Position** — industry structure and profit pools, named real competitors (using peer disclosures and specific traceable sources), structural moat sources and trend (widening, stable, or narrowing), and counter-evidence.
4. **Multi-Year Financial Engine & Recent Trajectory** — lead with **3–5 completed fiscal years** (growth quality, margins/ROIC, profit-to-cash conversion including SBC/dilution, balance sheet strength), then highlight **what changed in the latest quarter/YTD** where it signals an inflection. Present linearly (no hidden statement tabs); place full accounting reconciliations and granular schedules in collapsed `[!DETAIL]` blocks.
5. **Management & Capital Allocation** — where 3–5 years of cash actually went (reinvestment, M&A, buybacks vs. dilution — accurately distinguishing partial offset from full neutralisation), delivery against prior commitments, and ownership/incentive alignment.
6. **Future Prospects, Scenarios & Key Uncertainties** — reinvestment runway, plausible bull and bear causal chains, and structural disruption or execution risks.
7. **Valuation Context (What the Market Is Pricing In)** — placed *after* business and financial understanding. Date the share price and market cap/EV, show the multiples most relevant to the business across GAAP and cash-flow lenses, and present **multiple plausible interpretations** of what assumptions could justify or challenge them — never derive an implied growth rate from a bare multiple without explicit calculations, and never declare a stock cheap, expensive, or a buy/hold/sell.
8. **Open Questions & Signals to Watch** — 3–5 genuine unresolved analytical debates paired with concrete observable evidence to monitor.

Editorial discipline:

- **Top-down clarity and neutral tone.** Open sections with the governing factual takeaway and use **assertion-led subheadings**. Avoid promotional or evaluative labels (such as *elite*, *formidable*, *sweet spot*, *aggressive spree*, or *not deeply cheap*); present the supporting evidence so the investor forms their own view.
- **Intuition before jargon, precision in explanations.** Ground unfamiliar business models in concrete examples before introducing abbreviations. Keep distinct financial concepts separate in prose and glossaries (e.g., stock vs. flow metrics like ACV vs. NNACV), and never oversimplify approximations (such as treating an SBC deduction from FCF as a literal second cash payment).
- **Cross-check consistency.** Verify that every figure in prose, tables, expandable row `definitions`, study notes, and glossary entries agrees unambiguously with the Python calculator output.
- **Unified depth with unobtrusive study aids.** Write every report clearly enough to stand on its own without expanding collapsible blocks. Keep all important business implications and financial reasoning visible in the main prose. Add concise, collapsed `[!EXPLAIN]` study notes only where a brief conceptual refresher genuinely helps; let the HTML **Study aids** toggle (ON by default) control `[!EXPLAIN]` notes and inline glossary lookups without changing analytical depth.

## 5. Audit, publish, and verify

Follow [report-format.md](references/report-format.md) and publish with [publish.py](scripts/publish.py):

1. Run `--audit` first to check core reading time (`est_read_minutes`), matched glossary terms, unresolved `--require` terms, and review candidates. Keep inline terminology curated and unobtrusive (baseline terms stay suppressed unless required).
2. Publish one unified Markdown and standalone HTML pair under `research/<company>/YYYY-MM-DD-<slug>` without overwriting prior revisions.
3. Inspect both outputs for broken directives, missing citations, formatting issues, or unintentional bloat. Link the HTML first, then the Markdown.
