# Render a research report

Write the report once in UTF-8 Markdown. From the repository root, run:

```powershell
python .agents/skills/financial-analysis/scripts/render.py research/<company>/<dated-report>.md
```

On systems that expose Python 3 as `python3`, use that command in place of `python`.

The renderer creates a matching `.html` next to the Markdown. It uses Python 3.10 or later and the standard library. It embeds the shared stylesheet in the HTML. Open the file directly in a browser and use the browser's Print or Save as PDF action. Source links still point to their original publishers and require connectivity to visit.

Reports use a muted dark palette on screen and a light, ink-friendly palette in print. Both styles are embedded in the same HTML file.

The command protects existing HTML. Use `--replace` only when intentionally regenerating the HTML from an edited Markdown file with the same stem. Publish a new revision under a new stem to preserve previously delivered reports.

## Authoring format

- Start with a single `# Company name` title. Place the research date and reporting period before the first `##` section. The contents list uses `##` sections and `###` subsections.
- Use paragraphs, bold, italic, inline code, single-line list items, pipe tables, and inline links. Use `---:` for numeric columns. This is a defined report format with no raw HTML, images, or general-purpose Markdown extensions.
- Keep source links in Markdown beside the claims they support. HTML assigns a number to each source URL and links citations to the source index. The index retains the supplied document and section labels. Links in a dedicated Sources, Core sources, or References section stay as written.
- Calculate comparisons and worked examples with the Financial Analysis Skill before writing. Keep the results in the Markdown so both formats show the same figures and AI readers can reuse them.
- Use the following blockquote for a worked example. The HTML opens it by default and readers can collapse it. Prefix each line, including Markdown table rows and chart declarations inside the example, with `>`.

```markdown
> [!LEARN] Where each $100 of revenue goes
>
> Show the calculation, then tie it to the company and explain the limitations.
```

Use `**Takeaway.**`, `**Assumption.**`, `**Early signal.**`, or `**Milestone.**` at the start of a paragraph when its existing text merits a callout. For a short causal diagram, add a comment within the relevant scenario. The prose remains the explanation.

```markdown
<!-- flow: ["Trigger","Operating effect","Financial consequence"] -->
```

## Financial table presentation

Place an optional one-line comment before a table to identify the latest period, select up to four material rows for an overview, or mark the beginning of a row group. The renderer uses the exact labels and numbers from the table. Pick metrics that fit the company's economics. Each field is optional, and an overview needs a latest column. Designate forecast and estimates tables with `"status":"forecast"`.

```markdown
<!-- table: {"latest":"Latest quarter","overview":["Revenue"],"unit":"USD millions","groups":{"Revenue":"Scale and profitability"},"status":"reported"} -->
| USD millions | Prior year | Latest quarter |
| --- | ---: | ---: |
| Revenue | 80.0 | 100.0 |
```

## Charts from tables

Add a one-line chart comment directly below its table. Blank lines and additional chart comments can follow that table. Use exact table labels and common units for the selected values. A row chart compares a metric across selected columns. A column chart takes the categories from the table's first column.

```markdown
| USD millions | Prior year | Latest quarter |
| --- | ---: | ---: |
| Revenue | 80.0 | 100.0 |

<!-- chart: {"title":"Quarterly revenue","unit":"USD millions","row":"Revenue","columns":["Prior year","Latest quarter"]} -->
<!-- chart: {"title":"Latest quarter","unit":"USD millions","column":"Latest quarter"} -->
```

Set `type` when it clarifies the relationship. A bar chart is the default. Use `line` for ordered, evenly spaced periods. Use `stacked` or `donut` for complete, mutually exclusive parts of a whole. Set `maximum` when the total is known, for example 100 for percentages. A `waterfall` needs an opening total, signed changes, and a closing total. Use `rows` on a column chart to select or order its entries. Use `note` to explain material qualifications, such as an adjustment already included in the closing total.

Use plain numbers with optional currency symbols, grouping commas, or percent signs. Use an em dash or `N/A` for unavailable values. Bars and lines label gaps. Compositions and waterfalls require all selected inputs. Ranges and footnoted numbers belong in tables or prose. Leave the chart out if the inputs cannot be represented on a common scale. Data labels and the source table remain readable without the graphics.
