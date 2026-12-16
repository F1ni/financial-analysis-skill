"""Offline regression suite. Run python -m unittest discover -s tests -v."""
import json
import re
import shutil
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".agents/skills/financial-analysis/scripts"
sys.path.insert(0, str(SCRIPTS))
import calculate
import publish
import render
import terminology as terms

CSS = (SCRIPTS / "report.css").read_text("utf8")
DRAFT = """# Synthetic operator

Research date 16 December 2026 · NYSE SYN · FY2025

**Core truth.** Subscription scale lifted operating leverage while working capital absorbed cash. [Results](https://example.org/report)

## 1. The Business Model

<!-- flow: {"title":"How contracts become cash","steps":["Annual contract signed","Cash billed upfront","Revenue recognised over 12 months"]} -->

Customers sign annual contracts billed upfront, creating deferred revenue. [Results](https://example.org/report)

> [!EXPLAIN] Why deferred revenue differs from cash collected
>
> Upfront billing brings in cash today while revenue is spread evenly over the service period.

## 2. Multi-Year Financial Engine

Free cash flow (FCF) fell despite higher sales. [Results](https://example.org/report)

<!-- table: {"latest":"FY2025","overview":["Revenue","Operating margin"],"unit":"USD millions","status":"reported"} -->
| USD millions | FY2023 | FY2024 | FY2025 |
| --- | ---: | ---: | ---: |
| Revenue | 80 | 100 | 125 |
| Operating margin | 10.0% | 12.5% | 15.0% |

<!-- chart: {"type":"line","title":"Revenue trajectory","unit":"USD millions","row":"Revenue","columns":["FY2023","FY2024","FY2025"]} -->

> [!DETAIL] Full operating bridge
>
> | Item | FY2025 |
> | --- | ---: |
> | Net income | 14 |
> | Working capital | -4 |
> | Operating cash flow | 10 |
>
> [Cash statement](https://example.org/report)

## 3. Open Questions & Signals to Watch

**Key debate.** Slower collections could require new borrowing if enterprise payment terms lengthen. [Cash](https://example.org/report)
"""


def batch(path):
    rows = json.loads(path.read_text("utf8"))
    return {key: Decimal(row["value"]) for key, row in calculate.calculate_batch(rows).items()}


class Calculator(unittest.TestCase):
    def test_cagr_and_average(self):
        results = calculate.calculate_batch([
            {"id": "cagr_3y", "op": "cagr", "values": ["133.1", "100", "3"]},
            {"id": "avg_margin", "op": "average", "values": ["10", "12.5", "15"]},
            {"id": "bad_cagr", "op": "cagr", "values": ["-5", "10", "3"]},
            {"id": "bad_periods", "op": "cagr", "values": ["20", "10", "0"]},
            {"id": "bad_avg", "op": "average", "values": []},
        ])
        self.assertEqual(Decimal(results["cagr_3y"]["value"]).quantize(Decimal("0.01")), Decimal("10.00"))
        self.assertEqual(Decimal(results["avg_margin"]["value"]), Decimal("12.5"))
        self.assertIsNone(results["bad_cagr"]["value"])
        self.assertIsNone(results["bad_periods"]["value"])
        self.assertIsNone(results["bad_avg"]["value"])

    def test_invalid_comparisons_and_gaps(self):
        for op, values in [("growth", [1, 0]), ("growth", [1, -1]), ("ratio", [1, 0]), ("percent", [None, 2])]:
            result = calculate.calculate_batch([dict(id="change", op=op, values=values)])["change"]
            self.assertIsNone(result["value"])
            self.assertIn("reason", result)
        table = [["Metric", "Q1"], ["a", "1"], ["b", "N/A"], ["c", "3"]]
        for kind in ("bar", "line", "donut", "stacked", "waterfall"):
            chart = render.render_chart(dict(type=kind, title="Gap", unit="USD", column="Q1"), table)
            if kind in ("bar", "line"):
                self.assertIn("Unavailable", chart)
            else:
                self.assertEqual(chart, "")


class Publishing(unittest.TestCase):
    def test_distributable_cli_and_frozen_vocabulary(self):
        with TemporaryDirectory() as folder:
            target = Path(folder)
            skill = shutil.copytree(SCRIPTS.parent, target / "installed", ignore=shutil.ignore_patterns("__pycache__"))
            draft = target / "source.md"
            draft.write_text(DRAFT, encoding="utf8")

            def run(script, *args):
                return subprocess.run(
                    [sys.executable, skill / "scripts" / script, *args],
                    cwd=target, capture_output=True, text=True, check=True,
                ).stdout

            audit = json.loads(run("publish.py", draft, "--audit", "--require", "Unfamiliar metric"))
            self.assertEqual(audit["unresolved"], ["Unfamiliar metric"])
            self.assertGreater(audit["reading_stats"]["core_words"], 20)
            self.assertIn("est_read_minutes", audit["reading_stats"])

            run("publish.py", draft, "--out", "result", "--scope", "deep-dive")
            (skill / "references/glossary.json").write_text("[]", encoding="utf8")
            source = target / "result.md"
            archived = target / "copy.md"
            shutil.copyfile(source, archived)
            run("render.py", archived)
            self.assertEqual(source.with_suffix(".html").read_bytes(), archived.with_suffix(".html").read_bytes())

    def test_scopes_and_unified_controls(self):
        for scope, label in [*publish.SCOPES.items(), ("initial", "Company deep dive")]:
            md, html = publish.prepare(DRAFT, scope=scope)
            self.assertIn(label, md)
            self.assertIn(label, html)
            self.assertIn('id="toggle-study"', html)
            self.assertIn('id="toggle-theme"', html)
            self.assertIn("default-src 'none'", html)
            self.assertNotIn("<script", html)
            self.assertIn('<details class="study-aid">', html)
            self.assertIn('<details class="detail-block">', html)
            self.assertIn('<svg class="line-svg"', html)
            self.assertIn('class="reading-note note-core"', html)
            self.assertIn('class="reading-note note-debate"', html)
            self.assertIn('<figure class="flow-figure">', html)
        with self.assertRaises(ValueError):
            publish.prepare(DRAFT, scope="invalid")

    def test_glossary_off_skips_term_loading(self):
        with patch.object(publish, "load_terms", side_effect=AssertionError):
            md, html = publish.prepare(DRAFT, glossary="off")
            self.assertNotIn(terms.MARKER, md)
            # Study aids toggle still appears because DRAFT has an [!EXPLAIN] block
            self.assertIn('id="toggle-study"', html)

    def test_reject_tasks_lost_sources_and_empty_sections(self):
        for text in [
            "Calculate the ratio.", "Open the report.", "What changed?",
            "[Only citation](https://example.org)", "| Sales | 1 |", "<!-- flow: [] -->",
        ]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                publish.prepare(
                    DRAFT.replace(
                        "Upfront billing brings in cash today while revenue is spread evenly over the service period.",
                        text,
                    )
                )
        empty_section = "# Firm\n\nMeta\n\n## Only study\n\n> [!EXPLAIN] Concept\n>\n> Plain explanation.\n"
        with self.assertRaises(ValueError):
            publish.prepare(empty_section)
        homepage_cite = DRAFT.replace("https://example.org/report", "https://example.org/")
        self.assertEqual(publish.generic_citations(homepage_cite), ["https://example.org/"])
        with self.assertRaisesRegex(ValueError, "bare homepages"):
            publish.prepare(homepage_cite)

    def test_archive_is_self_contained(self):
        md, html = publish.prepare(DRAFT)
        with patch.object(terms, "load_terms", side_effect=AssertionError):
            self.assertEqual(render.Report().render(md, CSS), html)
        self.assertIn("[Definition source](https://", md)
        self.assertNotRegex(html, r"<(?:script|iframe|link|img)\b")
        with self.assertRaises(ValueError):
            publish.prepare(md)
        with self.assertRaises(ValueError):
            render.Report().render(md.replace("Definition source](https:", "Definition source](javascript:"), CSS)

    def test_financial_definitions_follow_their_rows(self):
        table = """<!-- table: {"definitions":{"Revenue":"Sales before expenses & tax."}} -->
| Metric | FY2025 |
| --- | ---: |
| Revenue | 12 |
| Expenses | 10 |
"""
        draft = DRAFT + "\n" + table + "\n" + table
        md, html = publish.prepare(draft)
        definition_ids = re.findall(r'aria-controls="(metric-definition[^"]*)"', html)
        self.assertEqual(definition_ids, ["metric-definition", "metric-definition-2"])
        for target in definition_ids:
            self.assertIn(f'aria-controls="{target}">Revenue</summary>', html)
            self.assertIn(
                f'</th><td class="right">12</td></tr>'
                f'<tr class="metric-definition" id="{target}">'
                '<td colspan="2"><p>Sales before expenses &amp; tax.</p>',
                html,
            )
        self.assertEqual(render.Report().render(md, CSS), html)
        with self.assertRaisesRegex(ValueError, "unique row labels"):
            publish.prepare(draft.replace('"Revenue":', '"Unknown":'))

    def test_legacy_rendering_and_statement_tabs_archive_compatibility(self):
        old = render.Report().render((ROOT / "examples/synthetic-earnings.md").read_text("utf8"), CSS)
        self.assertIn("cannot establish", old)
        self.assertIn("bar-chart", old)
        self.assertNotIn("popovertarget", old)
        self.assertNotIn("<script", old)

        archived_sn = ROOT / "research/servicenow/2026-12-16-q3-2026-analysis-beginner.md"
        if archived_sn.exists():
            rendered = render.Report().render(archived_sn.read_text("utf8"), CSS)
            self.assertIn('class="statement-tabs"', rendered)
            self.assertIn('class="lesson study-aid"', rendered)
            self.assertIn('id="toggle-study"', rendered)
            self.assertIn('id="toggle-theme"', rendered)
            self.assertNotIn("<script", rendered)

    def test_exclusive_publication(self):
        with TemporaryDirectory() as folder:
            stem = Path(folder) / "research"
            report = publish.prepare(DRAFT)
            old = Path(str(stem) + ".html")
            old.write_text("previous", encoding="utf8")
            with self.assertRaises(FileExistsError):
                publish.save(report, stem)
            self.assertEqual(list(stem.parent.iterdir()), [old])
            self.assertEqual(old.read_text(), "previous")
            self.assertEqual(len(publish.save(report, stem.parent / "revision")), 2)

    def test_quotes_and_unique_ids(self):
        md = DRAFT + '\n> Ordinary quotation\n\n## Term 0\n\n[EBITDA](https://example.org/stock) and ' + chr(96) + 'SBC' + chr(96) + '\n'
        published_md, html = publish.prepare(md)
        self.assertIn("Ordinary quotation", published_md)
        ids = re.findall(' id="([^"]+)"', html)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse({"EBITDA", "SBC"} & {x for item in terms.unpack(published_md)[1] for x in item["aliases"]})
        self.assertTrue(set(re.findall('(?:popovertarget="|href="#)([^"]+)"', html)) <= set(ids))


class Glossary(unittest.TestCase):
    def test_sources_and_no_prompts(self):
        items = terms.load_terms(["advertising", "chips", "lending"], include_basic=True)
        terms.Terms(items)
        for item in items:
            self.assertTrue(item["source"].startswith("https://"))
            for field in ("short", "detail"):
                self.assertIsNone(publish.PROMPT.search(item[field]), item["term"])

    def test_curated_basic_suppression_and_overrides(self):
        text = "# Firm\n\nNon-GAAP FCF and free cash flow. Loan vintage. Revenue. Working capital. ROIC."
        md, html = publish.prepare(text)
        # Revenue is marked basic so suppressed by default; FCF, working capital, ROIC match
        self.assertNotIn("**Revenue.**", md)
        self.assertIn("**Working capital.**", md)
        self.assertIn("**Return on invested capital (ROIC).**", md)
        self.assertNotIn("**Loan vintage.", md)
        self.assertIn('class="word-plain"', html)
        self.assertIn("**Loan vintage.", publish.prepare(text, domains=["lending"])[0])
        self.assertIn("**Revenue.**", publish.prepare(text, include_basic=True)[0])
        self.assertIn("**Revenue.**", publish.prepare(text, required=["revenue"])[0])
        self.assertLess(html.index('id="financial-glossary"'), html.index("</main>"))

    def test_unknown_and_local_term(self):
        draft = "# Firm\n\nUnfamiliar XYZ retention rate."
        self.assertIn("XYZ", publish.scan(draft, terms.load_terms()).candidates)
        with self.assertRaises(ValueError):
            publish.prepare(draft, required=["XYZ"])
        with TemporaryDirectory() as folder:
            path = Path(folder) / "terms.json"
            item = dict(term="Synthetic term", aliases=["XYZ"], short="A test label.", source="https://example.org")
            path.write_text(json.dumps([item]), encoding="utf8")
            md, html = publish.prepare(draft, custom=path, required=["XYZ"])
            self.assertIn("A test label.", html)
            self.assertIn("A test label.", md)
            item["aliases"] = ["working capital"]
            path.write_text(json.dumps([item]), encoding="utf8")
            with self.assertRaises(ValueError):
                publish.prepare(draft, custom=path)


class FinancialExamples(unittest.TestCase):
    def test_all_comparative_cells(self):
        for path in [ROOT / "examples/saas.md", *sorted((ROOT / "tests/fixtures").glob("*.md"))]:
            columns = []
            for line in path.read_text("utf8").splitlines():
                if not line.startswith("|"):
                    columns = []
                    continue
                cells = render.cells(line)
                if not columns:
                    columns = cells
                    continue
                if "YoY" not in columns or "---" in line:
                    continue
                latest = columns.index("YoY") - 1

                def number(value):
                    return Decimal(value.replace(",", "").rstrip("%"))

                for prior, key in [(1, "YoY"), (2, "QoQ")]:
                    if key not in columns:
                        continue
                    shown = cells[columns.index(key)]
                    op = "growth" if shown.endswith("%") else "difference"
                    if cells[latest].endswith("%"):
                        self.assertTrue(shown.endswith(" pp"))
                    result = calculate.calculate(op, [number(cells[latest]), number(cells[prior])])
                    actual = number(shown.removesuffix(" pp"))
                    self.assertEqual(actual, result.quantize(actual), (path, cells[0], key))

    def test_real_industry_fixtures_publish_cleanly(self):
        folder = ROOT / "tests/fixtures"
        for name, required in [
            ("fabrinet", {"Customer concentration", "Customer warrant"}),
            ("nebius", {"Deferred revenue", "Convertible notes"}),
        ]:
            with self.subTest(company=name):
                draft = (folder / f"{name}.md").read_text("utf8")
                md, html = publish.prepare(draft, scope="follow-up", custom=folder / f"{name}-terms.json")
                _, glossary = terms.unpack(md)
                titles = {i["term"] for i in glossary}
                self.assertFalse(required - titles)
                self.assertNotIn("Chart omitted", html)
                self.assertEqual(render.Report().render(md, CSS), html)
                path = folder / f"{name}-calc.json"
                results = batch(path)
                for row in json.loads(path.read_text("utf8")):
                    self.assertEqual(results[row["id"]], Decimal(row["expected"]))

    def test_saas_example_publishes_cleanly(self):
        folder = ROOT / "examples"
        draft = (folder / "saas.md").read_text("utf8")
        md, html = publish.prepare(draft, scope="deep-dive", custom=folder / "saas-terms.json")
        _, glossary = terms.unpack(md)
        titles = {i["term"] for i in glossary}
        self.assertTrue({"Working capital", "Operating leverage", "Dollar-based net retention"} <= titles)
        self.assertNotIn("Customer warrant", titles)
        self.assertEqual(render.Report().render(md, CSS), html)
        results = batch(folder / "saas-calc.json")
        self.assertEqual(results["cash"], 47754)
        self.assertEqual(results["adj_recon"], 67247)
        self.assertEqual(results["retention_yoy"], -4)


if __name__ == "__main__":
    unittest.main()
