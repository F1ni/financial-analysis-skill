"""Publish one verified draft as separate, self-contained research reports."""
import argparse
import json
import re
from pathlib import Path

from render import Report
from terminology import MARKER, Terms, load_terms, snapshot, unpack

SCOPES = {"initial": "Initial research", "update": "Earnings update", "follow-up": "Targeted follow-up"}
MODES = ("beginner", "normal", "both")
LESSON = re.compile(r"^> ?\[!LEARN\] (.+)$")
PROMPT = re.compile(r"\b(?:your turn|quiz|homework|test yourself|try it yourself|your answer)\b|"
                    r"(?:^|[.!?] )(?:check|locate|calculate|divide|multiply|rebuild|find|subtract|"
                    r"try|open|reconstruct|work out|compare|look up|start with|add up)\b", re.I)


def shared(draft):
    """Only accept removable insights in a purpose-written publication draft."""
    lines = draft.splitlines()
    core = []
    i = 0
    while i < len(lines):
        match = LESSON.fullmatch(lines[i])
        if not match:
            if "[!LEARN]" in lines[i]:
                raise ValueError("Use a standalone titled LEARN block.")
            core.append(lines[i])
            i += 1
            continue
        if i and lines[i-1].startswith(">"):
            raise ValueError("Separate quotations from insights with a blank line.")
        insight = [match[1]]
        i += 1
        while i < len(lines) and lines[i].startswith(">"):
            line = lines[i][1:].strip()
            if line.startswith(("#", "|", ">", "<!--", "[!LEARN]")) or "](" in line:
                raise ValueError("Keep citations, tables, headings and diagrams in the shared analysis.")
            if line:
                insight.append(line)
            i += 1
        if len(insight) < 2 or any(PROMPT.search(line) or "?" in line for line in insight):
            raise ValueError("Give a complete explanation instead of assigning an exercise.")
        if core and not core[-1].strip() and i < len(lines) and not lines[i].strip():
            i += 1
    result = "\n".join(core).strip() + "\n"
    if re.search(r"^## .+\n\s*(?=#{1,2} |\Z)|^### .+\n\s*(?=#{1,3} |\Z)", result, re.M):
        raise ValueError("Empty shared section. Move the analysis out of the insight before publishing.")
    return result


def scan(markdown, items):
    terms = Terms(items, audit=True)
    Report(terms).render(markdown, "")
    return terms


def missing(terms, required):
    covered = {alias.casefold() for item in terms.selected() for alias in item["aliases"]}
    return sorted(name for name in required if name.casefold() not in covered)


def prepare(draft, mode="beginner", scope=None, glossary="auto", domains=(), custom=None,
            required=()):
    # Recognise only our own edition header. A legacy lesson may contain the
    # sole evidence for a claim, so conversions from legacy files need review.
    archive = re.match(r"^(# [^\n]+)\n\n<!-- research-edition: beginner ([a-z-]+) -->\n"
                       r"\*\*Beginner\*\* · ([^\n]+)\n\n", draft)
    if archive and mode == "normal":
        previous = archive[2]
        if SCOPES.get(previous) != archive[3] or scope not in (None, previous):
            raise ValueError("Conversion must preserve the original research scope.")
        scope = previous
        body, _ = unpack(draft)
        draft = archive[1] + "\n\n" + body[archive.end():]
    if scope is None:
        scope = "initial"
    if mode not in MODES or scope not in SCOPES or glossary not in ("auto", "on", "off"):
        raise ValueError("Invalid mode, scope or glossary setting.")
    if MARKER in draft or "<!-- research-edition:" in draft:
        raise ValueError("Prepare a fresh shared draft before converting an archived report.")
    core = shared(draft)
    items = None
    rendered = {}
    css = Path(__file__).with_name("report.css").read_text(encoding="utf-8")
    for edition in MODES[:2] if mode == "both" else (mode,):
        text = draft if edition == "beginner" else core
        title, _, body = text.strip().partition("\n")
        if not title.startswith("# ") or not body.strip():
            raise ValueError("Include a company title and the shared analysis.")
        md = (f"{title}\n\n<!-- research-edition: {edition} {scope} -->\n"
              f"**{edition.title()}** · {SCOPES[scope]}\n\n{body.strip()}\n")
        if glossary == "on" or (glossary == "auto" and edition == "beginner"):
            if items is None:
                items = load_terms(domains, custom)
            terms = scan(md, items)
            gaps = missing(terms, required)
            if gaps:
                raise ValueError("Missing or unused required terms: " + ", ".join(gaps))
            selected = terms.selected()
            if selected:
                md += "\n" + snapshot(selected)
        rendered[edition] = (md, Report().render(md, css))
    return rendered


def save(reports, stem):
    targets = {stem.parent / f"{stem.name}-{mode}.{ext}": data
               for mode, pair in reports.items() for ext, data in zip(("md", "html"), pair)}
    for path in targets:
        if path.exists():
            raise FileExistsError(f"{path} exists. Choose an unused revision.")
    stem.parent.mkdir(parents=True, exist_ok=True)
    for path, data in targets.items():
        with path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(data)
    return list(targets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--out", type=Path, help="Unused output stem, without extension")
    parser.add_argument("--mode", choices=MODES, default="beginner")
    parser.add_argument("--scope", choices=SCOPES, help="Defaults to initial or the original scope on conversion")
    parser.add_argument("--glossary", choices=("auto", "on", "off"), default="auto")
    parser.add_argument("--domain", action="append", default=[], help="Include a scoped vocabulary (repeatable)")
    parser.add_argument("--terms", type=Path, help="Report-local JSON additions and overrides")
    parser.add_argument("--require", action="append", default=[], help="Require coverage of a term (repeatable)")
    parser.add_argument("--audit", action="store_true", help="Show matched terms and possible gaps without saving")
    args = parser.parse_args()
    try:
        draft = args.draft.read_text(encoding="utf-8-sig")
        if args.audit:
            terms = scan(shared(draft) if args.mode == "normal" else draft, load_terms(args.domain, args.terms))
            print(json.dumps({"matched": [t["term"] for t in terms.selected()],
                              "unresolved": missing(terms, args.require),
                              "review_candidates": sorted(terms.candidates, key=str.casefold)}, indent=2))
            return
        if not args.out:
            parser.error("Specify --out or --audit.")
        reports = prepare(draft, args.mode, args.scope, args.glossary, args.domain, args.terms, args.require)
        for path in save(reports, args.out):
            print(path)
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
