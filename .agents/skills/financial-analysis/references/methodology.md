# Research Methodology & Analytical Standards

This reference defines how to research a public company from first principles, how to distill comprehensive research into an **~8–12 minute high-comprehension report**, and how to adapt depth across workflows and industries.

## 1. Two-stage research discipline

Never dump raw filing notes straight into a report. Separate **research** from **synthesis**:

1. **Research broad and deep.** Pull 3–5 years of annual filings, the latest quarterly results, the proxy statement (DEF 14A), competitor filings, earnings call transcripts, and credible industry/financial reporting. Verify numbers in [calculate.py](../scripts/calculate.py).
2. **Distill to the 3–5 drivers that matter.** Identify what genuinely governs this company's economics, durability, and long-term per-share outcomes. Cut routine line-item commentary and defensive accounting filler from the main narrative; move detailed bridges, GAAP-to-non-GAAP reconciliations, and granular schedules into collapsed `[!DETAIL]` blocks.

**Target reading budget:** Aim for **~2,000–3,000 core narrative words (~8–12 minutes)** on an Initial Deep Dive, excluding tables, collapsed `[!DETAIL]` blocks, `[!EXPLAIN]` study notes, and the glossary. Expand when a complex multi-segment business, conglomerate, or financial institution genuinely requires more explanation — never sacrifice a vital causal explanation merely to hit a word count.

## 2. Three-tier source hierarchy

| Tier | Sources | Role in the report |
| --- | --- | --- |
| **Tier 1 (Mandatory for financials)** | Company 10-K / 20-F (3–5 years), latest 10-Q / 6-K, official earnings releases, DEF 14A proxy, investor day decks, SEC EDGAR / official regulators | Required basis for all reported financial statements, accounting policies, segment disclosures, debt terms, ownership, and formal guidance. |
| **Tier 2 (Competitive & execution reality)** | Competitor 10-Ks / releases, earnings call transcripts (current and 1–3 years prior), reputable industry/regulatory bodies | Essential for testing competitive claims, mapping industry structure, and verifying whether management delivered on past commitments. |
| **Tier 3 (Market & independent context)** | Yahoo Finance (dated share price, market cap, consensus), established financial/trade journalism, credible analyst commentary | Useful for current valuation context, consensus expectations, and independent scrutiny. Never overrides Tier 1 facts. |

**Excluded:** SEO content farms, anonymous or unverified social media commentary, and AI-generated summaries.

**Epistemic labelling:** Clearly distinguish verified historical facts, management explanations/targets, third-party estimates, and analytical interpretations. When sources conflict (for example, company-defined organic growth vs. third-party market share data, or management's adjusted FCF vs. GAAP operating cash flow), explain the discrepancy explicitly.

## 3. Initial deep-dive chapter standards

### Snapshot & Executive Synthesis
- Open immediately with a crisp 2–3 sentence plain-English explanation of **what the company does and who pays it**.
- Follow with a **`**Core truth.**`** or bulleted synthesis of the **3–4 defining realities** of the business right now (the Minto Pyramid governing thoughts — the reader should grasp the entire shape of the company in 60 seconds).
- Include a compact **vitals strip** (4–6 key figures via a table `overview` directive: scale, multi-year growth, profitability, cash/debt posture, and dated valuation multiple).

### 1. The Business Model
Explain the business as an owner before showing full financial statements:
- **Customer problem & buying decision:** Who uses the product, who approves the budget, why do they buy, and how mission-critical is it?
- **How money flows:** Pricing model (subscription, usage, transaction fee, spread, hardware + consumables), billing/collection timing, repeat purchase mechanics, and route to market. Include a concise `<!-- flow: ... -->` value-flow diagram when it clarifies the cycle.
- **Segment mix & operating drivers:** Show revenue (and profit, where disclosed) by segment or product line. Name the **2–3 operational KPIs** that actually drive financial output (e.g., net retention and cRPO for SaaS; deposits, NIM, and net charge-offs for lenders; volume, ASP, and utilisation for industrials).

### 2. Industry & Competitive Position
Understand the pond before judging the fish:
- **Industry structure:** Secular growth drivers, market concentration, value-chain bargaining power (customers and suppliers), cyclicality, and regulation.
- **Real competitive landscape:** Name the actual rivals and substitutes (including in-house alternatives and adjacent platforms). Where competitor disclosures support an aligned comparison, include a compact **peer snapshot table** noting any accounting/period limits.
- **Structural moat audit:** Separate operational execution from durable barriers (**switching costs, scale economies, network effects, intangible assets/brand/regulation, cost/process advantages, or counter-positioning**). State clearly whether evidence suggests the advantage is **widening, stable, or narrowing**, and surface the strongest **counter-evidence** challenging the moat.

### 3. Multi-Year Financial Engine & Recent Trajectory
Connect business mechanics to financial receipts linearly (do **not** use hidden `statement-tabs`):
- **Multi-year foundation (3–5 completed fiscal years):** Show a compact multi-year table (revenue, CAGR, gross/operating margins, net income or EPS, operating cash flow, capex, conventional FCF, and net cash/debt — adapted to the sector) paired with 1–2 crisp visual charts (e.g., revenue/margin line chart or cash waterfall). Use 5 years when a cycle, major acquisition, or investment wave changes the interpretation.
- **Growth quality:** Separate organic volume/price/mix from acquisitions, currency, and accounting timing. Call out customer or channel concentration.
- **Profitability & returns on capital:** Explain fixed vs. variable cost leverage, GAAP vs. management-adjusted margins (quantifying key exclusions like SBC and acquisition amortisation), and capital efficiency (ROIC or sector-appropriate return metric where inputs are clean).
- **Cash conversion & dilution reality:** Reconcile accounting profit to operating cash flow and conventional free cash flow. Quantify stock-based compensation alongside net share-count change and buybacks. Tuck full line-item bridges into a collapsed `[!DETAIL]` block so the main prose stays crisp.
- **Balance sheet & funding resilience:** Cash and usable liquidity, debt load and maturity wall, credit lines, goodwill/intangibles from M&A, and off-balance-sheet commitments (cloud/purchase obligations, leases).
- **What changed recently (Latest quarter / YTD):** Devote focused attention to the latest period specifically where it confirms or contradicts the multi-year story — inflections in growth, margin compression/expansion, major deals, or cash-flow divergence. Put granular YoY/QoQ statement tables in a collapsed `[!DETAIL]` block when they would otherwise bog down the narrative.

### 4. Management & Capital Allocation
Evaluate stewardship by actions and track record rather than rhetoric:
- **Where cash went (3–5 year view):** Quantify cumulative operating cash flow and how management deployed it across organic CapEx/R&D, acquisitions, buybacks, dividends, and debt changes.
- **Reinvestment & M&A discipline:** Assess whether past capital deployment strengthened core returns or diluted them (watch goodwill growth, write-downs, or widening GAAP vs. adjusted gaps).
- **Buybacks vs. dilution:** Distinguish buybacks that genuinely shrink share count at sensible prices from buybacks that merely offset SBC.
- **Execution against prior commitments:** Use prior filings or transcripts to check whether management hits long-term targets or repeatedly shifts goalposts.
- **Ownership & incentives:** Summarize insider ownership and executive compensation metrics from the latest proxy (DEF 14A) — are incentives tied to durable per-share value/ROIC or short-term adjusted metrics?

### 5. Future Prospects, Scenarios & Key Uncertainties
- **Reinvestment runway:** Where can the company plausibly deploy incremental capital over the next 5–10 years (new products, geographies, pricing, adjacencies), and what structural constraints limit it?
- **Plausible Bull and Bear causal paths:** Trace 1–2 concrete bull paths and 1–2 concrete bear paths from **trigger → operational mechanism → financial consequence** (paired with `<!-- flow: ... -->` sequences). Explicitly note what must happen for each path to become material.
- **Structural risks:** Focus on thesis-breaking risks (technological disruption, competitive bundling, funding/credit stress, concentration, regulatory shifts) rather than generic boilerplate 10-K risk lists.

### 6. Valuation Context (What the Market Is Pricing In)
Always place valuation **after** establishing understanding of the business and financials:
- **Dated snapshot:** State share price, date, market capitalisation, net debt, and enterprise value (with source).
- **Business-appropriate multiples:** Select the 2–3 lenses that actually fit the business (e.g., EV/Sales, EV/FCF, and GAAP vs. adjusted P/E for software; P/TBV and P/E for banks; EV/EBIT and FCF yield for mature industrials). Show both GAAP and adjusted bases when they diverge materially.
- **Implied expectations (Expectations Investing lens):** Explain what growth rate, margin trajectory, or durability the current valuation roughly implies — and compare against the company's historical trend or consensus estimates (dated and attributed).
- **Limitations of the lens:** Explain what the multiples miss (e.g., temporary acquisition distortions, SBC drag on EV/FCF, cyclical peak/trough earnings). **Never** state a target price, "undervalued/overvalued" verdict, or investment recommendation.

### 7. Open Questions & Signals to Watch
Close with **3–5 genuine unresolved debates** — the exact judgment calls an investor must make in their own notes to build a thesis:
- Frame each item as a real analytical tension backed by evidence on both sides (using `**Key debate.**` where appropriate), **never** as a school-style quiz or homework assignment.
- Pair each debate with **concrete future evidence / falsification signals** (what specific metric, disclosure, or competitive event over the next 4–8 quarters would strengthen or weaken each side).

## 4. Sector lenses

Adapt metrics and structure to the business rather than forcing one rigid template:

- **Software / SaaS:** Subscription vs. services mix, renewal/net retention with exact denominator, cRPO/RPO, deferred revenue, GAAP vs. adjusted margins, SBC as % of revenue vs. share-count change, hosting/AI infrastructure commitments.
- **Lenders / Banks / Fintech:** Net interest income & net interest margin (NIM), deposit base vs. wholesale funding costs, loan mix (held-for-sale vs. retained), credit quality (delinquencies, charge-offs, provisions), regulatory capital ratios (CET1), why conventional FCF is distorted by loan originations/sales.
- **Semiconductors / Manufacturing:** Fabless vs. integrated model, customer/foundry concentration, inventory cycles and channel inventory, gross margin utilisation sensitivity, design wins vs. realised revenue, CapEx cycles, export/geopolitical constraints.
- **Infrastructure / Capital-Intensive:** Capacity, utilisation, unit economics per asset, maintenance vs. growth CapEx, long-term customer contracts vs. debt maturities, funding runway, returns on incremental invested capital.
- **Consumer / Marketplaces:** Unit volume vs. pricing power, brand equity / repeat frequency, take rate and marketplace liquidity (supply vs. demand), customer acquisition payback, working-capital float.

## 5. Periodic updates, follow-ups, and comparisons

- **Periodic update (`update`):** Open with a 2–3 sentence business anchor, then focus on: (1) What changed structurally this period, (2) Updated financial trajectory (latest quarter/YTD against multi-year trend), (3) Capital allocation & guidance vs. prior commitments, (4) Updated valuation context and shift in key open debates. Keep to ~4–6 minutes (~1,000–1,500 core words).
- **Targeted follow-up (`follow-up`):** Answer the user's specific question directly with verified numbers, clear causal reasoning, and explicit limits. No forced 7-chapter template.
- **Peer comparison (`comparison`):** Align reporting periods, currencies, and accounting definitions explicitly; explain where metrics are not directly comparable before putting companies side by side; contrast business models, moats, financial engines, capital allocation, and implied valuation expectations.

## 6. Comprehension & study-aid standards

- **Core prose must stand alone.** Every business driver, financial cause-and-effect, accounting caveat, and citation belongs in the visible main body (or in `[!DETAIL]` for deep supporting tables). A reader who switches **Study aids OFF** must lose zero analytical depth.
- **Assertion-led headings & micro-hierarchy.** Use descriptive subheadings that convey the takeaway, keep paragraphs short (typically 3–5 sentences covering one clear point), and use bold lead-ins on structured bullets.
- **Concise, unobtrusive `[!EXPLAIN]` study notes.** Use sparingly (typically 2–5 per deep dive) only where a brief 2–3 sentence conceptual refresher unlocks a financial or industry mechanism (e.g., how deferred revenue creates a gap between GAAP profit and cash flow). Never assign exercises, questions, or manual calculations inside `[!EXPLAIN]`.
- **Curated glossary density.** Let the default curated glossary highlight meaningful financial and industry concepts without cluttering prose with elementary terms like "revenue" or "balance sheet." Add report-local `--terms` definitions for genuinely unfamiliar issuer-specific metrics (e.g., `cRPO`, `net charge-off rate`, `take rate`).
