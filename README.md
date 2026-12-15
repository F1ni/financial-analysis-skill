# Financial Analysis Skill

Research a public company's results, compare reporting periods, and explain what changed in the business. The skill starts with official disclosures, uses a Python calculator for derived figures, and can turn a Markdown report into a standalone HTML file.

## Use it in Codex

Clone this repository and open the checkout as a Codex project. The skill lives in `.agents/skills/financial-analysis/`. For use in another project, copy that entire `financial-analysis` folder into the other project's `.agents/skills/` directory and start a new session.

## Research in Codex

Beginner is the default. It adds company-specific explanations, quick definitions and a sourced glossary. Normal preserves the financial evidence, completed calculations, reconciliations, business implications and uncertainty. Both modes use the same company research. An investor’s experience with finance does not determine how much company context to include.

| Example prompt | Result |
| --- | --- |
| Research Fabrinet as a company I have never studied. | Initial Beginner review with products, customers, economics, competition, financial position and risks |
| Analyse the latest Nebius earnings in Normal mode. | Focused update with historical comparisons, investment, cash use and funding |
| Research Cloudflare in both modes using the same sources and calculations. | Two separate Markdown and standalone HTML pairs |
| Explain the change in Cloudflare retention in Beginner mode. | Targeted explanation without a full report |
| Compare Microsoft and Alphabet in Normal mode, include a glossary and save both formats. | Shared comparison with optional terminology and explicit comparability limits |
| Convert this existing report to Normal mode and preserve the original evidence date. | New revision with the original findings and essential accounting qualifications |

Codex handles research, scope selection, verification and writing. Python calculates metrics and publishes the completed draft. Initial reviews and requested updates are saved under `research/<company>/`. Comparisons and ordinary follow-ups are saved on request. Reported financials require usable official disclosures. Yahoo Finance is supplementary. Definitions have their own supporting references.

## Offline example

Python 3.10+ with the standard library is enough for publishing. These commands use an existing historical Cloudflare analysis of Q4 and FY2024. The example includes quarterly YoY and QoQ columns, a regional breakdown, retention, the balance sheet, cash flow and scenarios. The numbers in the draft were authored from disclosures and the calculator results. Publishing does not fetch data or refresh figures.

```sh
python .agents/skills/financial-analysis/scripts/calculate.py examples/saas-calc.json
python .agents/skills/financial-analysis/scripts/publish.py examples/saas.md --audit --terms examples/saas-terms.json --require "working capital"
python .agents/skills/financial-analysis/scripts/publish.py examples/saas.md --scope initial --mode both --terms examples/saas-terms.json --out research/cloudflare/fy2024
```

Open the resulting fy2024-beginner.html or fy2024-normal.html directly. Dotted terms support touch and keyboard interaction. Markdown, print and browsers without popovers retain the full glossary. Source links require connectivity. Existing files are protected, so choose a fresh output stem on subsequent runs.

[Scope and mode guidance](.agents/skills/financial-analysis/references/modes.md) and [publishing instructions](.agents/skills/financial-analysis/references/report-format.md) cover custom terminology, optional glossary settings, safe conversion and rendering from archived Markdown.

## Verification and layout

- Only [the skill directory](.agents/skills/financial-analysis/) is required for distribution. Its scripts, style sheets and references travel together.
- [Examples](examples/) contains editable drafts and calculation batches. [Tests](tests/) includes smaller historical Fabrinet and Nebius cases. Generated reports stay outside the distribution.
- [Review](review/) preserves earlier design research, prototype iterations and screenshots. Production does not import the review archive.
- Run `python -m unittest discover -s tests -v` from the repository root. For optional Chrome checks with Playwright installed, run `node tests/browser.cjs research/cloudflare/fy2024` after generating the example. Neither Chrome nor Playwright is a runtime dependency.

## Legacy renderer and calculator

From the repository root:

```sh
python .agents/skills/financial-analysis/scripts/calculate.py examples/calculations.json
python .agents/skills/financial-analysis/scripts/render.py examples/synthetic-earnings.md
```

Use `python3` or `py -3` if that is how your system runs Python. The calculator returns 25% year-over-year revenue growth, 4 percentage points of operating margin expansion, and an unavailable result for the missing consensus estimate. Open the generated `examples/synthetic-earnings.html` in your browser.

See the [skill instructions](.agents/skills/financial-analysis/SKILL.md) and the [report format](.agents/skills/financial-analysis/references/report-format.md). The [MIT license](LICENSE) applies to this repository.
