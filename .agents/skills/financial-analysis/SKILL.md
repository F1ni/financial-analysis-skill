---
name: financial-analysis
description: Research public companies, earnings, financial comparisons and follow-ups. Create or convert Beginner and Normal reports with verified figures, Python calculations, contextual definitions and standalone HTML.
---

# Financial analysis

## Choose scope and reading mode independently

- Default new research to Beginner. Honour Normal, both, glossary preferences and follow-up context. Decide whether the user needs initial company research, an earnings update or a targeted answer. An experienced investor can be new to this business. Follow [scope and mode guidance](references/modes.md).
- For conversions preserve the original evidence date and all shared analysis unless asked to refresh. Never discard a legacy teaching block before transferring its unique findings, numbers, qualifications and sources.

## Find the right disclosures

- The approved financial sources are official company sites, SEC EDGAR, equivalent official regulators outside the US, and Yahoo Finance. Start with company investor relations or the official regulator. Open the underlying disclosure and confirm the issuer, reporting period, and release date. Use official disclosures for reported results, management commentary, and guidance. Use Yahoo Finance for supplementary summaries, market data, and estimates.
- Require a usable official disclosure for the requested period. A sufficiently detailed official earnings release qualifies. If the search tool only returns snippets, open the official document through available browser or permitted retrieval tools. If focused attempts cannot locate or access one, stop financial analysis for that company and period and report the gap. Continue when an otherwise usable disclosure omits individual metrics or estimates.
- On a first review, consult the latest annual report for material context such as segment definitions, customer concentration, debt maturities, and risks. On updates, reuse relevant prior work and open older reports only as needed. Read relevant statements, notes, segment tables, reconciliations, and commentary before broadening the search.

## Extract and calculate

- Compare the latest period with its prior-year equivalent and the previous quarter when meaningful. Account for seasonality, fiscal calendars, amendments or restatements, and cumulative cash flow presentations. Use up to two years of history for a standard report and add trends where they explain material developments.
- Build a compact table around the metrics that describe scale, profitability, cash generation, and financial position for this business. Add material measures driven by its economics. A lender may need funding costs and credit performance. A data centre operator may need capital spending, cash burn, and financing. Consider segment mix, GAAP and adjusted results, stock-based compensation and dilution, and other measures where they explain the results.
- For side-by-side analyses, show the reported figures and explain comparisons limited by accounting definitions, fiscal periods, currency, or business model. Calculate harmonised metrics only when approved disclosures supply equivalent inputs. Check periods, units, currencies, sign conventions, and accounting basis before calculating. Render the difference between two percentage values in percentage points.
- Use [the Python calculator](scripts/calculate.py) for derived figures. Pass a JSON array of requests with `id`, `op`, and `values` over stdin or as a JSON file. Batch related calculations and use `--help` for operation details. Use a small deterministic Python calculation for formulas beyond the built-in operations. Keep calculations at source precision until display. Include derived values only when Python has returned them. Identify unavailable calculations and missing inputs.

## Explain the business through the numbers

- Prioritise material changes and connect each to its operational driver, the relevant financial statement, and the consequences. Explain when a positive headline comes with a cost or a negative headline reflects timing or investment. Trace differences between revenue, profit, and cash flow where material. For adjusted metrics, identify meaningful exclusions and what they imply for comparability and shareholder economics.
- Write one complete analysis with worked numerical reconciliations. Add optional Beginner insights on why the results matter, using completed company examples. Never assign exercises, reading or calculations. Keep definitions in the glossary. Interpret requested valuation in context, including the denominator, assumptions and limits. No universal thresholds.
- Separate verified results, management explanations, guidance, analyst estimates, and your inferences. Show what changed in guidance when a comparable prior range is available. Call a beat or miss only with a verifiable pre-release estimate for the same period and accounting basis. Check the date, period, and basis for guidance-versus-consensus comparisons too. Date estimates and market data, and flag uncertain or unavailable comparisons.

## Return evidence ready for the report

Return the period and sources, concise table, material drivers and teaching examples, guidance and expectations, evidence relevant to scenarios and monitoring, and unresolved gaps. Cite the underlying disclosure near tables and material claims, with a statement, section, or page locator where useful. Resolve material conflicts from official disclosures when possible. Flag what remains uncertain and omit or clearly qualify dependent calculations. If a tool is unavailable to the delegated agent, pass candidate official links or sourced calculation inputs back to the parent so it can complete the affected step. Stop looking for optional information once the likely approved sources have been checked.

## Assemble and save the research

- Resolve the company and reporting period. Use the latest official results if the user gave no period. Ask only when the ambiguity could materially change the research. Reuse relevant reports when available and refresh claims that depend on newer results, prices, or estimates.
- Scale the report to the request. An initial review explains what the company sells, how it earns revenue, who it serves, and where its advantages and growth opportunities come from. An earnings update prioritises changes since the last relevant results. Follow with financial performance, worked examples, guidance and expectations, scenarios, and signals to monitor where the evidence supports each item.
- For substantive reviews, trace a small number of plausible bull and bear scenarios from the trigger through the business to revenue, profits, cash flow, financial health, or valuation. Flag uncertainties, barriers, what would make the effect material, and early signals. Use calculated sensitivities only when the inputs can be justified.
- Keep the output factual and educational. For requested opinions, assess the claim with evidence, assumptions, counterarguments, and uncertainty. Do formal valuation when asked. Exclude trade recommendations, target allocations, and buy, hold, or sell ratings.
- Save initial reviews and requested financial updates under `research/<company>/` with an unused dated stem. Save ordinary follow-ups and comparisons only on request. Follow the [report format](references/report-format.md) and use [publish.py](scripts/publish.py) to audit terms and publish Markdown and standalone HTML. Link HTML first, then Markdown for each edition. Check both formats and preserve prior files.
