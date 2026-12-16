"""Local terminology matching and self-contained report glossary snapshots."""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

LIBRARY = Path(__file__).resolve().parents[1] / "references" / "glossary.json"
MARKER = "<!-- financial-glossary-v1 -->"
TITLE = "Financial glossary"
ENTRY = re.compile(r"<!-- lookup: (.+) -->\n\*\*(.+?)\.\*\* (.*?) \[Definition source\]\((\S+)\)")
CANDIDATE = re.compile(
    r"\b(?:[A-Z]{2,}[a-z]?(?:[-/][A-Z]+)?|[A-Za-z]+(?:-[A-Za-z]+)+|"
    r"(?:[a-zA-Z]+ ){1,2}(?:ratio|margin|rate|yield|retention|expenditure|"
    r"utilisation|utilization|obligations|liabilities|assets|provisions|turnover|coverage))\b"
)


def validate(item):
    if not isinstance(item, dict):
        raise ValueError("Glossary entries must be objects.")
    aliases = item.get("aliases")
    if not isinstance(aliases, list) or not aliases:
        raise ValueError("Each term needs a list of aliases.")
    for s in [*aliases, item.get("term"), item.get("short"), item.get("source")]:
        if not isinstance(s, str) or not s.strip() or s != s.strip() or len(s.splitlines()) != 1:
            raise ValueError("Glossary fields must be nonempty single-line strings.")
    detail = item.get("detail", "")
    if not isinstance(detail, str) or len(detail.splitlines()) > 1 or detail.strip() != detail:
        raise ValueError("Invalid glossary detail.")
    url = urlsplit(item["source"])
    if (url.scheme != "https" or not url.hostname or url.username or
            re.search(r'[\s<>"\\]', item["source"])):
        raise ValueError("Definition sources must be public HTTPS URLs.")
    if any(c in item["term"] + item["short"] + detail for c in "<>*[]"):
        raise ValueError("Use plain text for glossary definitions.")
    return item


def load_terms(domains=(), custom=None, library=LIBRARY, include_basic=False, required=()):
    """A report override replaces one canonical entry, never the library.

    Entries marked ``"basic": true`` in the shared library are omitted by default
    so inline study aids stay concise and unobtrusive, unless ``include_basic`` is
    True or one of the entry's aliases is explicitly listed in ``required``.
    """
    required_keys = {name.casefold() for name in required}
    entries = {}
    for path in (library, custom):
        if path is None:
            continue
        rows = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(rows, list):
            raise ValueError("Expected a list of terms.")
        seen = set()
        for item in rows:
            validate(item)
            key = item["term"].casefold()
            if key in seen:
                raise ValueError(f"Duplicate term in {path}: {key}")
            seen.add(key)
            all_aliases = [item["term"], *item["aliases"]]
            explicitly_required = any(alias.casefold() in required_keys for alias in all_aliases)
            if path != custom:
                if item.get("scope") and item["scope"] not in domains and not explicitly_required:
                    continue
                if item.get("basic") and not include_basic and not explicitly_required:
                    continue
            aliases = entries.get(key, {}).get("aliases", []) + item["aliases"]
            item = dict(item)
            item["aliases"] = list(dict.fromkeys([item["term"], *aliases]))
            entries[key] = item
    return list(entries.values())


def snapshot(items):
    """Keep the visible definition and its source once, plus lookup metadata."""
    if not items:
        return ""
    rows = [MARKER, "## " + TITLE]
    for item in sorted(items, key=lambda t: t["term"].casefold()):
        data = json.dumps([item["aliases"], len(item["short"])], ensure_ascii=False)
        data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("--", r"\u002d\u002d")
        definition = (item["short"] + " " + item.get("detail", "")).rstrip()
        rows.append(f'<!-- lookup: {data} -->\n**{item["term"]}.** {definition} '
                    f'[Definition source]({item["source"]})')
    return "\n\n".join(rows) + "\n"


def unpack(markdown):
    body, marker, tail = markdown.partition(MARKER)
    if not marker:
        return markdown, []
    blocks = tail.strip().split("\n\n")
    if blocks[0] != "## " + TITLE or len(blocks) < 2:
        raise ValueError("Incomplete glossary snapshot.")
    items = []
    for block in blocks[1:]:
        match = ENTRY.fullmatch(block)
        if not match:
            raise ValueError("Invalid glossary entry. Regenerate from the authoring draft.")
        data, title, definition, source = match.groups()
        metadata = json.loads(data)
        if not isinstance(metadata, list) or len(metadata) != 2:
            raise ValueError("Invalid glossary metadata.")
        aliases, size = metadata
        if not isinstance(size, int) or not 0 < size <= len(definition):
            raise ValueError("Invalid quick definition length.")
        items.append(validate(dict(term=title, aliases=aliases, short=definition[:size],
                                   detail=definition[size:].strip(), source=source)))
    return body.rstrip() + "\n", items


class Terms:
    """Called on plain text by the existing Markdown parser, never on HTML."""
    def __init__(self, items, audit=False):
        self.items = items
        self.audit = audit
        self.found = set()
        self.marked = set()
        self.candidates = set()
        self.index = {}
        for i, item in enumerate(items):
            for alias in item["aliases"]:
                key = alias.casefold()
                if self.index.setdefault(key, i) != i:
                    raise ValueError(f"Ambiguous glossary alias: {alias}")
        pattern = "|".join(map(re.escape, sorted(self.index, key=len, reverse=True)))
        self.pattern = re.compile(r"(?<![\w-])(?:" + pattern + r")(?![\w-])", re.I) if pattern else None

    def selected(self):
        return [item for i, item in enumerate(self.items) if i in self.found]

    def plain(self, value):
        markups = []

        def unmatched(text):
            if self.audit:
                self.candidates.update(m[0] for m in CANDIDATE.finditer(text))
                self.candidates.update(re.findall(r"\b[A-Z]{2,}\b", text))
            return escape(text)

        pos = 0
        if self.pattern:
            for m in self.pattern.finditer(value):
                i = self.index.get(m[0].casefold())
                if i is None:
                    continue
                markups.append(unmatched(value[pos:m.start()]))
                self.found.add(i)
                label = escape(m[0])
                if self.audit or i in self.marked:
                    markups.append(label)
                else:
                    self.marked.add(i)
                    markups.append(self.control(i, label))
                pos = m.end()
        return "".join(markups) + unmatched(value[pos:])

    def control(self, i, label):
        item = self.items[i]
        key = f"meaning-{i}"
        return (f'<span class="word-plain">{label}</span>'
                f'<a class="word-link" href="#term-{i}">{label}</a>'
                f'<button type="button" class="word" popovertarget="{key}" '
                f'aria-label="{label} — definition">{label}</button>'
                f'<span class="meaning" popover="auto" id="{key}" role="dialog" '
                f'aria-labelledby="{key}-name" aria-describedby="{key}-text">'
                f'<button type="button" autofocus popovertarget="{key}" popovertargetaction="hide">Close</button>'
                f'<strong id="{key}-name">{escape(item["term"])}</strong>'
                f'<span id="{key}-text">{escape(item["short"])}</span></span>')

    def glossary(self):
        letters = {}
        rows = []
        for i, item in enumerate(self.items):
            title = escape(item["term"])
            letters.setdefault(item["term"][0].upper(), i)
            definition = escape((item["short"] + " " + item.get("detail", "")).rstrip())
            rows.append(f'<div class="entry" tabindex="-1" id="term-{i}"><dt>{title}</dt>'
                        f'<dd>{definition} <a href="{escape(item["source"])}" '
                        f'aria-label="Definition source for {title}">Source</a></dd></div>')
        jumps = ""
        if len(rows) >= 30:
            jumps = '<div class="letters" role="group" aria-label="Glossary initials">' + "".join(
                f'<a href="#term-{i}">{escape(letter)}</a>' for letter, i in letters.items()) + '</div>'
        return jumps + '<dl>' + "".join(rows) + '</dl>'
