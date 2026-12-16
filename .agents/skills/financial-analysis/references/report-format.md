# Author & Publish a Research Report

Follow [the research methodology](methodology.md). Author one UTF-8 Markdown draft containing the title, dated metadata line, complete analysis, optional collapsed `[!DETAIL]` technical blocks, and optional concise `[!EXPLAIN]` study notes. Omit scope headers and the generated glossary snapshot from the authoring draft.

Run commands from the repository root:

```powershell
python .agents/skills/financial-analysis/scripts/publish.py draft.md --audit --require "cRPO"
python .agents/skills/financial-analysis/scripts/publish.py draft.md --scope deep-dive --terms terms.json --out research/company/YYYY-MM-DD-deep-dive
```

## Publishing options

- `--scope deep-dive` (default; `initial` accepted as alias), `update`, `follow-up`, or `comparison`.
- `--glossary auto` (default), `on`, or `off`. In `auto`, the publisher appends the audited glossary snapshot so the HTML **Study aids** toggle (ON by default) provides inline quick definitions and a sourced glossary.
- `--domain chips`, `advertising`, or `lending` (repeatable) to activate sector vocabularies.
- `--terms terms.json` for report-local additions or issuer-specific overrides (same JSON schema as [glossary.json](glossary.json)).
- `--require "phrase"` (repeatable) to enforce glossary coverage of critical company/industry terms (also overrides `"basic": true` suppression for that term).
- `--include-basic` to include basic baseline vocabulary (`revenue`, `balance sheet`, etc.) if explicitly desired.
- `--audit` prints core word count, estimated read time (`est_read_minutes`), matched glossary terms, unresolved required terms, any generic homepage citations (`generic_citations`), and review candidates without writing files.

The publisher writes one unified Markdown + standalone HTML pair (`<out>.md` and `<out>.html`) and refuses to overwrite existing files. Choose a fresh dated stem for revisions.

## HTML presentation features (zero JavaScript)

The standalone HTML embeds [report.css](../scripts/report.css) and [glossary.css](../scripts/glossary.css) under strict `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'` and requires zero network calls to read:

- **Warm Light Mode default + Dark Mode toggle** in the masthead (pure CSS).
- **Study aids toggle (ON by default)** in the masthead (pure CSS). Toggling Study aids OFF cleanly hides `[!EXPLAIN]` study notes, inline dotted term triggers (converting them to plain text), and the Financial Glossary section, while preserving 100% of core analysis, `[!DETAIL]` blocks, tables, charts, and citations.
- **Print-ready light layout** via browser Print / Save as PDF.

## Authoring format

- Start with `# Company name · Subtitle` (single H1). Put the research date, ticker/exchange, reporting period, and share-price date on the metadata line before the first `##` heading.
- Use paragraphs, bold, italic, inline code, single-line lists, pipe tables (`---:` for numeric columns), and inline citations `[Source label](https://...)`. No raw HTML or images.
- Keep source links inline beside the claims they support. Every citation URL must point to a **specific filing, press release, quote page, or article** (bare root homepages like `https://example.com/` fail validation). HTML numbers each unique URL and builds the **Source index** automatically.
- **Do not use `<!-- statement-tabs -->` in new reports.** Present the financial engine linearly so key profitability, cash-conversion, and balance-sheet realities remain visible as the reader scrolls. (`render.py` retains statement-tabs parsing strictly for archived reports.)

### Collapsed blocks

Use `> [!DETAIL] Title` for secondary technical rigor (granular quarterly tables, full GAAP-to-non-GAAP bridges, multi-line cash flow reconciliations) that supports the core narrative without bloating the 8–12 minute reading flow. `[!DETAIL]` blocks remain collapsed by default, stay available even when Study aids are OFF, and may contain tables, charts, and citations.

```markdown
> [!DETAIL] Full 9M profit-to-cash reconciliation
>
> | USD millions | 9M2025 | 9M2026 |
> | --- | ---: | ---: |
> | GAAP net income | 1,347 | 1,044 |
> | Operating cash flow | 3,206 | 3,096 |
>
> [Q3 10-Q, cash flow statement](https://www.sec.gov/...)
```

Use `> [!EXPLAIN] Title` sparingly for concise (2–4 sentence) conceptual study notes controlled by the **Study aids** toggle. They render collapsed and unobtrusive by default. Keep citations, tables, charts, headings, and unique company evidence outside `[!EXPLAIN]`, and never include quizzes, questions, or exercises.

```markdown
> [!EXPLAIN] Why deferred revenue lifts operating cash ahead of GAAP profit
>
> Software companies often bill annual contracts upfront while recognising revenue month by month. The upfront cash boosts operating cash flow today, creating a deferred revenue liability that turns into recognised revenue over the contract term.
```

### Callout lead-ins

Start a paragraph with one of these bold prefixes to give it subtle left-border visual emphasis:
- **Core synthesis:** `**Core truth.**`, `**Takeaway.**`
- **Analytical tensions:** `**Key debate.**`, `**Counter-evidence.**`
- **Context & framing:** `**Valuation lens.**`, `**Assumption.**`, `**Early signal.**`, `**Milestone.**`

### Causal & value-flow diagrams

Place a one-line flow directive to visualize a business model, money flow, or bull/bear causal chain. Use either an array or a titled object:

```markdown
<!-- flow: {"title":"How an enterprise workflow becomes cash","steps":["Annual contract signed","Invoiced upfront (cash + deferred revenue)","Recognised monthly over 12–36 months","Renewal + expansion into adjacent modules"]} -->
<!-- flow: ["Trigger","Operating mechanism","Financial consequence"] -->
```

### Tables & inline definitions

Add an optional one-line `<!-- table: {...} -->` comment directly before a Markdown table:
- `latest`: highlights one column as the latest period.
- `overview`: up to 6 unique row labels from `latest` rendered as a clean vitals strip above the table.
- `unit`: unit context displayed above the overview strip.
- `groups`: maps starting row labels to group header names.
- `status`: `"reported"` or `"forecast"` (dashed header styling for estimates/guidance).
- `definitions`: maps exact row labels to short single-line plain-English explanations expandable right beneath that row.

```markdown
<!-- table: {"latest":"FY2025","overview":["Revenue","Operating margin","Conventional FCF"],"unit":"USD millions except margin","status":"reported","definitions":{"Conventional FCF":"Operating cash flow less cash capital expenditures."}} -->
| USD millions | FY2023 | FY2024 | FY2025 | 2Y CAGR |
| --- | ---: | ---: | ---: | ---: |
| Revenue | 8,971 | 10,984 | 13,278 | +21.7% |
| Operating margin | 8.5% | 12.4% | 13.7% | +5.2 pp |
| Conventional FCF | 2,704 | 3,415 | 4,576 | +30.1% |
```

### Charts from tables

Place one or more `<!-- chart: {...} -->` comments directly below a table, referencing exact row/column labels on a common unit:
- `type`: `"bar"` (default), `"line"` (rendered as crisp inline SVG with gridlines and direct labels — ideal for 3–5 year trends), `"stacked"`, `"donut"`, or `"waterfall"` (opening total, signed steps, closing total).
- Row series: `{"type":"line","title":"Revenue trajectory","unit":"USD millions","row":"Revenue","columns":["FY2023","FY2024","FY2025"]}`
- Column series: `{"type":"waterfall","title":"Profit to operating cash","unit":"USD millions","column":"9M2026","rows":[...]}`
- Optional `maximum` (for fixed percentage scales or composition totals) and `note`.

## Rendering archived Markdown

To render any saved or archived Markdown file without re-running terminology selection:

```powershell
python .agents/skills/financial-analysis/scripts/render.py research/<company>/<report>.md
```

Use `--replace` only when intentionally regenerating the matching `.html` after editing an existing `.md`.
