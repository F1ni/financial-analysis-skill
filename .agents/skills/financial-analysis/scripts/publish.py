"""Publish one verified draft as a self-contained Markdown and HTML research report."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from render import Report
from terminology import MARKER, Terms, load_terms, snapshot

SCOPES = {
    "deep-dive": "Company deep dive",
    "update": "Periodic update",
    "follow-up": "Targeted follow-up",
    "comparison": "Peer comparison",
}
SCOPE_ALIASES = {"initial": "deep-dive"}
STUDY_BLOCK = re.compile(r"^> ?\[!(EXPLAIN|LEARN)\] (.+)$")
DETAIL_BLOCK = re.compile(r"^> ?\[!DETAIL\] (.+)$")
PROMPT = re.compile(
    r"\b(?:your turn|quiz|homework|test yourself|try it yourself|your answer)\b|"
    r"(?:^|[.!?] )(?:check|locate|calculate|divide|multiply|rebuild|find|subtract|"
    r"try|open|reconstruct|work out|compare|look up|start with|add up)\b",
    re.I,
)
CITATION_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)")


def generic_citations(draft):
    """Return citation URLs that point only to a bare site homepage with no document path."""
    bad = []
    for _, url in CITATION_LINK.findall(draft):
        parsed = urlsplit(url)
        if not parsed.path.strip("/") and not parsed.query and not parsed.fragment:
            if url not in bad:
                bad.append(url)
    return bad


def validate_blocks(draft):
    """Validate study notes ([!EXPLAIN] / [!LEARN]) and technical detail ([!DETAIL]) blocks.

    Returns the core narrative text with study blocks and detail blocks removed
    so reading-time and empty-section checks verify the main flow stands on its own.
    """
    lines = draft.splitlines()
    core = []
    i = 0
    while i < len(lines):
        study = STUDY_BLOCK.fullmatch(lines[i])
        detail = DETAIL_BLOCK.fullmatch(lines[i])
        if not study and not detail:
            if "[!EXPLAIN]" in lines[i] or "[!LEARN]" in lines[i] or "[!DETAIL]" in lines[i]:
                raise ValueError("Use a standalone titled [!EXPLAIN] or [!DETAIL] block.")
            core.append(lines[i])
            i += 1
            continue
        if i and lines[i - 1].startswith(">"):
            raise ValueError("Separate quotations and callout blocks with a blank line.")
        if study:
            content = [study[2]]
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                line = lines[i][1:].strip()
                if line.startswith(("#", "|", ">", "<!--", "[!EXPLAIN]", "[!LEARN]", "[!DETAIL]")) or "](" in line:
                    raise ValueError("Keep citations, tables, headings and diagrams outside [!EXPLAIN] study notes.")
                if line:
                    content.append(line)
                i += 1
            if len(content) < 2 or any(PROMPT.search(line) or "?" in line for line in content):
                raise ValueError("Give a concise, complete explanation instead of assigning an exercise or question.")
        else:
            content = [detail[1]]
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                line = lines[i][1:].strip()
                if line:
                    content.append(line)
                i += 1
            if len(content) < 2:
                raise ValueError("Give content inside each [!DETAIL] block.")
        if core and not core[-1].strip() and i < len(lines) and not lines[i].strip():
            i += 1
    result = "\n".join(core).strip() + "\n"
    if re.search(r"^## .+\n\s*(?=#{1,2} |\Z)|^### .+\n\s*(?=#{1,3} |\Z)", result, re.M):
        raise ValueError("Empty main section. Keep core analysis outside collapsed study or detail blocks.")
    return result


def reading_stats(draft):
    """Estimate core reading time (excluding tables, directives, study notes and detail blocks)."""
    core = validate_blocks(draft)
    prose_lines = []
    for line in core.splitlines():
        s = line.strip()
        if not s or s.startswith(("|", "<!--")):
            continue
        # Strip inline markdown links to just their visible text (or drop bare citation links)
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        prose_lines.append(cleaned)
    words = len(re.findall(r"\b[\w'-]+\b", " ".join(prose_lines)))
    return {"core_words": words, "est_read_minutes": round(words / 230.0, 1)}


def scan(markdown, items):
    terms = Terms(items, audit=True)
    Report(terms).render(markdown, "")
    return terms


def missing(terms, required):
    covered = {alias.casefold() for item in terms.selected() for alias in item["aliases"]}
    return sorted(name for name in required if name.casefold() not in covered)


def prepare(draft, scope="deep-dive", glossary="auto", domains=(), custom=None,
            required=(), include_basic=False):
    scope = SCOPE_ALIASES.get(scope, scope)
    if scope not in SCOPES or glossary not in ("auto", "on", "off"):
        raise ValueError("Invalid scope or glossary setting.")
    if MARKER in draft or "<!-- research-scope:" in draft or "<!-- research-edition:" in draft:
        raise ValueError("Prepare a clean authoring draft without archived metadata or glossary snapshots.")
    generic = generic_citations(draft)
    if generic:
        raise ValueError("Use specific filing or article URLs instead of bare homepages: " + ", ".join(generic))
    validate_blocks(draft)
    title, _, body = draft.strip().partition("\n")
    if not title.startswith("# ") or not body.strip():
        raise ValueError("Include a company title and the report analysis.")
    md = (f"{title}\n\n<!-- research-scope: {scope} -->\n"
          f"**{SCOPES[scope]}**\n\n{body.strip()}\n")
    if glossary in ("auto", "on"):
        items = load_terms(domains, custom, include_basic=include_basic, required=required)
        terms = scan(md, items)
        gaps = missing(terms, required)
        if gaps:
            raise ValueError("Missing or unused required terms: " + ", ".join(gaps))
        selected = terms.selected()
        if selected:
            md += "\n" + snapshot(selected)
    css = Path(__file__).with_name("report.css").read_text(encoding="utf-8")
    return md, Report().render(md, css)


def save(report, stem):
    md, html = report
    targets = {
        stem.parent / f"{stem.name}.md": md,
        stem.parent / f"{stem.name}.html": html,
    }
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
    parser.add_argument(
        "--scope",
        choices=(*SCOPES, *SCOPE_ALIASES),
        default="deep-dive",
        help="Report scope (default: deep-dive)",
    )
    parser.add_argument("--glossary", choices=("auto", "on", "off"), default="auto")
    parser.add_argument("--domain", action="append", default=[], help="Include a scoped vocabulary (repeatable)")
    parser.add_argument("--terms", type=Path, help="Report-local JSON additions and overrides")
    parser.add_argument("--require", action="append", default=[], help="Require coverage of a term (repeatable)")
    parser.add_argument("--include-basic", action="store_true", help="Also match basic baseline terms in glossary")
    parser.add_argument("--audit", action="store_true", help="Show matched terms, gaps and reading stats without saving")
    args = parser.parse_args()
    try:
        draft = args.draft.read_text(encoding="utf-8-sig")
        if args.audit:
            stats = reading_stats(draft)
            items = load_terms(args.domain, args.terms, include_basic=args.include_basic, required=args.require)
            terms = scan(draft, items)
            matched = [t["term"] for t in terms.selected()]
            print(json.dumps({
                "reading_stats": stats,
                "matched_count": len(matched),
                "matched": matched,
                "unresolved": missing(terms, args.require),
                "generic_citations": generic_citations(draft),
                "review_candidates": sorted(terms.candidates, key=str.casefold),
            }, indent=2))
            return
        if not args.out:
            parser.error("Specify --out or --audit.")
        report = prepare(draft, args.scope, args.glossary, args.domain, args.terms, args.require, args.include_basic)
        for path in save(report, args.out):
            print(path)
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
