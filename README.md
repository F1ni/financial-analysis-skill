# Financial Analysis Skill

Research a public company's results, compare reporting periods, and explain what changed in the business. The skill starts with official disclosures, uses a Python calculator for derived figures, and can turn a Markdown report into a standalone HTML file.

## Use it in Codex

Clone this repository and open the checkout as a Codex project. The skill lives in `.agents/skills/financial-analysis/`. For use in another project, copy that entire `financial-analysis` folder into the other project's `.agents/skills/` directory and start a new session.

Try this prompt:

> Use the financial-analysis skill to review the latest official earnings for a public company I name. Compare revenue and operating margin year over year and quarter over quarter where comparable, explain what drove the changes, and include a worked example. Save the Markdown and HTML reports.

Research requires access to the underlying public disclosures. The calculator and renderer work offline with Python 3.10 or later and use only the standard library.

## Try it offline

From the repository root:

```sh
python .agents/skills/financial-analysis/scripts/calculate.py examples/calculations.json
python .agents/skills/financial-analysis/scripts/render.py examples/synthetic-earnings.md
```

Use `python3` or `py -3` if that is how your system runs Python. The calculator returns 25% year-over-year revenue growth, 4 percentage points of operating margin expansion, and an unavailable result for the missing consensus estimate. Open the generated `examples/synthetic-earnings.html` in your browser.

See the [skill instructions](.agents/skills/financial-analysis/SKILL.md) and the [report format](.agents/skills/financial-analysis/references/report-format.md). The [MIT license](LICENSE) applies to this repository.
