"""Offline regression suite. Run python -m unittest discover -s tests -v."""
import json
import shutil
import subprocess
from decimal import Decimal
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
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

Synthetic figures for testing.

## Financial performance

### Revenue and cash

Revenue rose as working capital absorbed cash. [Results](https://example.org/report)

## Worked examples

Free cash flow (FCF) fell despite higher sales.

> [!LEARN] Why collections matter
>
> An unpaid invoice lifts revenue before it brings in cash.

## Scenarios

Slower collections could increase borrowing. [Cash](https://example.org/report)
"""


def batch(path):
    rows = json.loads(path.read_text("utf8"))
    return {key: Decimal(row["value"]) for key, row in calculate.calculate_batch(rows).items()}


class Publishing(unittest.TestCase):
    def test_distributable_cli_and_frozen_vocabulary(self):
        with TemporaryDirectory() as folder:
            target = Path(folder)
            skill = shutil.copytree(SCRIPTS.parent, target/"installed", ignore=shutil.ignore_patterns("__pycache__"))
            draft = target/"source.md"
            draft.write_text(DRAFT,encoding="utf8")
            def run(script, *args):
                return subprocess.run([sys.executable,skill/"scripts"/script,*args],cwd=target,
                                      capture_output=True,text=True,check=True).stdout
            audit=json.loads(run("publish.py",draft,"--audit","--require","Unfamiliar metric"))
            self.assertEqual(audit["unresolved"],["Unfamiliar metric"])
            run("publish.py",draft,"--out","result","--scope","update","--mode","both")
            (skill/"references/glossary.json").write_text("[]")
            for mode in ["beginner","normal"]:
                source=target/f"result-{mode}.md"
                archived=target/f"copy-{mode}.md"
                shutil.copyfile(source,archived)
                run("render.py",archived)
                self.assertEqual(source.with_suffix(".html").read_bytes(),archived.with_suffix(".html").read_bytes())

    def test_independent_scope_and_mode(self):
        self.assertEqual(list(publish.prepare(DRAFT)), ["beginner"])
        for scope, label in publish.SCOPES.items():
            for mode in publish.MODES:
                pair = publish.prepare(DRAFT, mode, scope)
                self.assertEqual(set(pair), {"beginner","normal"} if mode=="both" else {mode})
                for edition, (md, html) in pair.items():
                    self.assertIn(label, md)
                    self.assertIn(label, html)
                    self.assertEqual("Financial glossary" in md, edition=="beginner")
                    self.assertEqual("unpaid invoice" in html, edition=="beginner")
                    self.assertIn("Free cash flow (FCF) fell", md)
        with self.assertRaises(ValueError):
            publish.prepare(DRAFT, scope="invalid")

    def test_opt_in_and_out(self):
        md, html = publish.prepare(DRAFT, "normal", glossary="on")["normal"]
        self.assertIn("Financial glossary", md)
        self.assertNotIn("<details", html)
        with patch.object(publish, "load_terms", side_effect=AssertionError):
            publish.prepare(DRAFT,"normal")
            self.assertNotIn(terms.MARKER, publish.prepare(DRAFT,glossary="off")["beginner"][0])

    def test_conversion_keeps_original_scope_and_evidence(self):
        pair=publish.prepare(DRAFT,"both","update")
        archive=pair["beginner"][0]
        self.assertEqual(publish.prepare(archive,"normal")["normal"],pair["normal"])
        with self.assertRaises(ValueError):
            publish.prepare(archive,"normal","initial")

    def test_reject_tasks_lost_sources_and_empty_sections(self):
        for text in ["Calculate the ratio.", "Open the report.", "What changed?",
                     "[Only citation](https://example.org)", "| Sales | 1 |", "<!-- flow: [] -->"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                publish.prepare(DRAFT.replace("An unpaid invoice lifts revenue before it brings in cash.", text))
        with self.assertRaises(ValueError):
            publish.prepare((ROOT/"examples/synthetic-earnings.md").read_text("utf8"),"both")

    def test_legacy_rendering(self):
        old = render.Report().render((ROOT/"examples/synthetic-earnings.md").read_text("utf8"), CSS)
        self.assertIn("cannot establish",old)
        self.assertIn("bar-chart",old)
        self.assertNotIn("popovertarget",old)
        self.assertNotIn("<script",old)

    def test_archive_is_self_contained(self):
        md, html = publish.prepare(DRAFT)["beginner"]
        with patch.object(terms, "load_terms", side_effect=AssertionError):
            self.assertEqual(render.Report().render(md,CSS),html)
        self.assertIn("[Definition source](https://",md)
        self.assertIn("default-src 'none'",html)
        self.assertNotRegex(html,r"<(?:script|iframe|link|img)\b")
        with self.assertRaises(ValueError):
            publish.prepare(md)
        with self.assertRaises(ValueError):
            render.Report().render(md.replace("Definition source](https:", "Definition source](javascript:"),CSS)

    def test_exclusive_publication(self):
        with TemporaryDirectory() as folder:
            stem = Path(folder)/"research"
            reports = publish.prepare(DRAFT,"both")
            old = Path(str(stem)+"-normal.html")
            old.write_text("previous",encoding="utf8")
            with self.assertRaises(FileExistsError):
                publish.save(reports,stem)
            self.assertEqual(list(stem.parent.iterdir()),[old])
            self.assertEqual(old.read_text(),"previous")
            self.assertEqual(len(publish.save(reports,stem.parent/"revision")),4)

    def test_quotes_and_markup(self):
        md = DRAFT + '\n> Ordinary quotation\n\n## Term 0\n\n[EBITDA](https://example.org/stock) and ' + chr(96)+'SBC'+chr(96)+'\n'
        pair = publish.prepare(md,"both")
        self.assertIn("Ordinary quotation",pair["normal"][0])
        html = pair["beginner"][1]
        ids = re.findall(' id="([^"]+)"',html)
        self.assertEqual(len(ids),len(set(ids)))
        self.assertFalse({"EBITDA","SBC"} & {x for item in terms.unpack(pair["beginner"][0])[1] for x in item["aliases"]})
        self.assertTrue(set(re.findall('(?:popovertarget="|href="#)([^"]+)"',html)) <= set(ids))


class Glossary(unittest.TestCase):
    def test_sources_and_no_prompts(self):
        items=terms.load_terms(["advertising","chips","lending"])
        terms.Terms(items)
        for item in items:
            self.assertTrue(item["source"].startswith("https://"))
            for field in ("short","detail"):
                self.assertIsNone(publish.PROMPT.search(item[field]),item["term"])

    def test_aliases_longest_match_and_domain(self):
        text="# Firm\n\nNon-GAAP FCF and free cash flow. Loan vintage. Revenue. Working capital."
        md, html=publish.prepare(text)["beginner"]
        self.assertEqual(html.count('class="word"'),4)
        self.assertNotIn("Generally accepted accounting principles",md)
        self.assertNotIn("**Loan vintage.",md)
        self.assertIn("**Loan vintage.",publish.prepare(text,domains=["lending"])["beginner"][0])
        self.assertLess(html.index('id="financial-glossary"'),html.index('</main>'))

    def test_unknown_and_local_term(self):
        draft="# Firm\n\nUnfamiliar XYZ retention rate."
        self.assertIn("XYZ",publish.scan(draft,terms.load_terms()).candidates)
        with self.assertRaises(ValueError):
            publish.prepare(draft,required=["XYZ"])
        with TemporaryDirectory() as folder:
            path=Path(folder)/"terms.json"
            item=dict(term="Synthetic term", aliases=["XYZ"],short="A test label.",source="https://example.org")
            path.write_text(json.dumps([item]))
            md,html=publish.prepare(draft,custom=path,required=["XYZ"])["beginner"]
            self.assertIn("A test label.",html)
            self.assertIn("A test label.",md)
            item["aliases"]=["revenue"]
            path.write_text(json.dumps([item]))
            with self.assertRaises(ValueError):
                publish.prepare(draft,custom=path)


class FinancialExamples(unittest.TestCase):
    def test_all_comparative_cells(self):
        for path in [ROOT/"examples/saas.md", *sorted((ROOT/"tests/fixtures").glob("*.md"))]:
            columns = []
            for line in path.read_text("utf8").splitlines():
                if not line.startswith("|"):
                    columns = []
                    continue
                cells=render.cells(line)
                if not columns:
                    columns=cells
                    continue
                if "YoY" not in columns or "---" in line:
                    continue
                latest=columns.index("YoY")-1
                def number(value):
                    return Decimal(value.replace(",","").rstrip("%"))
                for prior,key in [(1,"YoY"),(2,"QoQ")]:
                    if key not in columns:
                        continue
                    shown=cells[columns.index(key)]
                    op="growth" if shown.endswith("%") else "difference"
                    if cells[latest].endswith("%"):
                        self.assertTrue(shown.endswith(" pp"))
                    result=calculate.calculate(op,[number(cells[latest]),number(cells[prior])])
                    actual=number(shown.removesuffix(" pp"))
                    self.assertEqual(actual,result.quantize(actual),(path,cells[0],key))

    def paired(self, name, folder, scope):
        draft=(folder/f"{name}.md").read_text("utf8")
        pair=publish.prepare(draft,"both",scope,custom=folder/f"{name}-terms.json")
        bm,bh=pair["beginner"]
        nm,nh=pair["normal"]
        body, glossary=terms.unpack(bm)
        self.assertEqual(publish.shared(body).split("\n",4)[4],nm.split("\n",4)[4])
        self.assertEqual(bh.split('<section class="references"')[1],nh.split('<section class="references"')[1])
        self.assertEqual(re.findall(r'<sup.*?</sup>',bh),re.findall(r'<sup.*?</sup>',nh))
        for component in ["<figure","<table",'class="flow"','class="overview"']:
            self.assertEqual(bh.count(component),nh.count(component))
        self.assertIn("| YoY | QoQ |",nm)
        self.assertNotIn("Chart omitted",bh)
        self.assertIn("<details",bh)
        self.assertNotIn("<details",nh)
        self.assertEqual(render.Report().render(bm,CSS),bh)
        return nm, {i["term"] for i in glossary}

    def test_real_industry_fixtures(self):
        folder=ROOT/"tests/fixtures"
        for name, required in [("fabrinet",{"Customer concentration","Customer warrant"}),
                               ("nebius",{"Deferred revenue","Convertible notes"})]:
            with self.subTest(company=name):
                md,titles=self.paired(name,folder,"follow-up")
                self.assertFalse(required-titles)
                path=folder/f"{name}-calc.json"
                results=batch(path)
                for row in json.loads(path.read_text("utf8")):
                    self.assertEqual(results[row["id"]],Decimal(row["expected"]))
                for key,value in results.items():
                    if key.endswith(("_yoy","_qoq")):
                        self.assertIn(f"{value:+.1f}",md)
                self.assertIn("8.9 percentage point" if name=="fabrinet" else "$1,221.7m shortfall",md)

    def test_saas(self):
        folder=ROOT/"examples"
        md,titles=self.paired("saas",folder,"initial")
        self.assertTrue({"Working capital","Revenue","Operating leverage","Dollar-based net retention"} <= titles)
        self.assertNotIn("Customer warrant",titles)
        results=batch(folder/"saas-calc.json")
        self.assertEqual(results["cash"],47754)
        self.assertEqual(results["adj_recon"],67247)
        self.assertEqual(results["retention_yoy"],-4)
        self.assertIn("111% | -4 pp | +1 pp",md)
        self.assertIn("47.754 | -2.962 | +2.475",md)
        self.assertIn("26.9% | +6.9%",md)
        for k,v in results.items():
            if k.startswith("annual_"):
                self.assertIn(f"{v:+.1f}%",md)

    def test_invalid_comparisons_and_gaps(self):
        for op,values in [("growth",[1,0]),("growth",[1,-1]),("ratio",[1,0]),("percent",[None,2])]:
            result=calculate.calculate_batch([dict(id="change",op=op,values=values)])["change"]
            self.assertIsNone(result["value"])
            self.assertIn("reason",result)
        table=[["Metric","Q1"],["a","1"],["b","N/A"],["c","3"]]
        for kind in ("bar","line","donut","stacked","waterfall"):
            chart=render.render_chart(dict(type=kind,title="Gap",unit="USD",column="Q1"),table)
            if kind in ("bar","line"):
                self.assertIn("Unavailable",chart)
            else:
                self.assertEqual(chart,"")

    def test_historical_reports(self):
        for company in ["amd","amd-initial","meta","sofi"]:
            archived=ROOT/f"review/v3/{company}-beginner.md"
            if not archived.exists():
                self.skipTest("Optional historical design archive absent")
            draft=archived.read_text("utf8").split("## Financial glossary")[0]
            self.assertIn("## Worked examples",publish.shared(draft))
            self.assertIn("<figure",render.Report().render(draft,CSS))
            self.assertEqual(re.findall(r"^(\|.*|<!--.*)$",draft,re.M),
                             re.findall(r"^(\|.*|<!--.*)$",publish.shared(draft),re.M))


if __name__=="__main__":
    unittest.main()
