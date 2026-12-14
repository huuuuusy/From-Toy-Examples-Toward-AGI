"""Turn plain-text citations in hand-written pages into links, using data/papers.yaml.

Usage:
    python scripts/link_refs.py metrics/README.md checklist/README.md [--dry-run]

A citation looks like `Surname et al., "Title", Venue 2021`, `Surname and Other, Venue 2006`, or
`Surname et al., Short Name, Venue 2021`. It is matched to a paper by first-author surname and year
(plus or minus one), and ties are broken by word overlap with the title and venue. Citations that are
already links are left alone; unmatched ones are reported so they can be fixed by hand.
"""
import os
import re
import sys
import unicodedata

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CITE = re.compile(
    r"(?P<who>[A-Z][\w’'\-]+(?:\s+(?:et al\.|and\s+[A-Z][\w’'\-]+)))"   # Surname et al. / Surname and Other
    r",\s+(?P<rest>[^;|\n\[\]()]*?\b(?P<year>(?:19|20)\d{2})\b)"         # ..., up to the first year
)
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
VENUE_ALIAS = {
    "tpami": "pattern anal mach intell", "ijcv": "int comput vis", "tip": "image process",
    "tcyb": "cybern", "cvpr": "comput vis pattern recognit cvpr", "iccv": "int conf comput vis iccv",
    "eccv": "eur conf comput vis eccv", "neurips": "neural inf process syst neurips",
    "nips": "neural inf process syst nips", "icml": "int conf mach learn icml", "iclr": "learn represent iclr",
}
STOP = {"the", "a", "an", "of", "for", "and", "in", "on", "with", "to", "via", "by", "is", "are", "we", "et", "al"}


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()


def words(s):
    return {w for w in re.findall(r"[a-z0-9]+", fold(s)) if w not in STOP and len(w) > 1}


def best_link(rec):
    links = rec.get("links") or {}
    return links.get("doi") or links.get("arxiv") or links.get("url")


def load_index():
    recs = yaml.safe_load(open(os.path.join(ROOT, "data", "papers.yaml"), encoding="utf-8")) or []
    idx = {}
    for r in recs:
        first = re.split(r",| and ", r["authors"])[0].replace(" et al.", "").strip()
        surname = fold(first.split()[-1]) if first else ""
        idx.setdefault(surname, []).append(r)
    return idx


def match(idx, who, rest, year):
    surname = fold(who.split()[0])
    cands = [r for r in idx.get(surname, []) if r.get("year") and abs(r["year"] - int(year)) <= 1 and best_link(r)]
    if not cands:
        return None
    text = words(rest)
    for w in list(text):
        text |= words(VENUE_ALIAS.get(w, ""))
    venue_words = set().union(*(words(v) for v in VENUE_ALIAS.values())) | {"workshops", "datasets", "benchmarks"}
    content = {w for w in text if w not in venue_words and not w.isdigit()}

    def score(r):
        s = len(text & words(r["title"])) * 2 + len(text & words(r.get("venue", "")))
        return s + (1 if r["year"] == int(year) else 0)

    if len(content) >= 2:  # the citation names the work: require some overlap with the title
        cands = [r for r in cands if content & words(r["title"])]
        if not cands:
            return None
    ranked = sorted(cands, key=score, reverse=True)
    if len(ranked) > 1 and score(ranked[0]) == score(ranked[1]):
        return None  # ambiguous: leave for manual linking
    return ranked[0]


def link_text(text, idx, report):
    out, pos = [], 0
    protected = [m.span() for m in LINK.finditer(text)]

    def inside(i):
        return any(a <= i < b for a, b in protected)

    for m in CITE.finditer(text):
        if inside(m.start()):
            continue
        rec = match(idx, m.group("who"), m.group("rest"), m.group("year"))
        span = m.group(0)
        if rec:
            out.append(text[pos:m.start()] + f"[{span}]({best_link(rec)})")
            report.append(("ok", span, rec["key"]))
        else:
            out.append(text[pos:m.end()])
            report.append(("--", span, ""))
        pos = m.end()
    out.append(text[pos:])
    return "".join(out)


def main():
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    idx = load_index()
    for f in files:
        path = os.path.join(ROOT, f) if not os.path.isabs(f) else f
        text = open(path, encoding="utf-8").read()
        report = []
        new = link_text(text, idx, report)
        print(f"== {f}: {sum(1 for r in report if r[0] == 'ok')} linked, {sum(1 for r in report if r[0] == '--')} unmatched")
        for status, span, key in report:
            print(f"  {status} {key:28s} {span[:110]}")
        if not dry and new != text:
            open(path, "w", encoding="utf-8").write(new)


if __name__ == "__main__":
    main()
