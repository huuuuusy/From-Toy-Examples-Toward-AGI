r"""Sync the paper list from the survey's LaTeX source.

Usage:
    python scripts/sync_from_paper.py --tex path/to/main.tex --bib path/to/main.bib

Text inside \iffalse ... \fi blocks and inside markup macros that wrap deleted text is ignored;
other markup macros are read as ordinary text.

Writes
    data/references.bib   every entry cited in the paper, in citation order
    data/papers.yaml      one record per paper: metadata, links, framework component(s), topic(s)

Entries already in data/papers.yaml are merged, not overwritten: manual fields such as `code`,
`tags`, or `note` and existing links are kept. Papers added by hand (`in_paper: false`) are preserved;
papers that are no longer cited are removed.
"""
import argparse
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(__file__))
from bibtools import latex_to_text, links_of, parse_bib, short_authors, venue_of  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paper section -> framework component (Fig. 2 of the survey)
SECTION_COMPONENT = {
    "Introduction": "Overview",
    "Visual Capability": "Visual Capability",
    "Proxy Task": "Proxy Task",
    "Data Environment": "Data Environment",
    "Evaluation System": "Evaluation System",
    "Evaluated Algorithm": "Evaluated Algorithm",
    "Summary and Outlook": "Outlook",
}
# Subsection title (prefix match, case-insensitive) -> topic
TOPICS = [
    ("Biologically Inspired", "Biological vision"),
    ("Cognitive Science", "Cognitive theories"),
    ("Perception and Processing of Static", "Cognitive theories"),
    ("Perception and Processing of Dynamic", "Cognitive theories"),
    ("From Findings to Evaluation Requirements", "Evaluation requirements"),
    ("Classification", "Classification"),
    ("Detection", "Detection"),
    ("Segmentation", "Segmentation"),
    ("Tracking", "Tracking"),
    ("Task Challenges", "Task challenges"),
    ("Coverage of the Evaluation Dimensions", "Capability dimensions"),
    ("Classical Small-scale", "Small-scale datasets"),
    ("Challenge and Competition", "Challenges and competitions"),
    ("Large-scale Datasets", "Large-scale datasets"),
    ("Specialized Scenario", "Specialized scenarios"),
    ("Datasets in the Era of Large Models", "Large-model data"),
    ("What Each Stage Held Fixed", "What each stage held fixed"),
    ("Evaluations in the Era of Large Models", "Large models"),
    ("Open-World, Interactive, Generative, and Process-Level", "Emerging evaluation settings"),
    ("Algorithms in the Era of Large Models", "Large models"),
    ("Pitfalls and Open Problems", "Pitfalls"),
    ("Capability", "Outlook"),
    ("Evaluation Realization", "Outlook"),
    ("Co-evolution Toward General Visual Capability", "Outlook"),
]
# Tables (by label) -> topic; a citation inside a table is filed under the table's topic
TABLE_TOPIC = {"tab:survey-comparison": "Related surveys", "tab:bio-eval": "Evaluation requirements",
               "tab:capability-dimensions": "Capability dimensions", "tab:dataset-dynamic": "Dynamic-vision datasets",
               "tab:mllm-eval": "Large models"}


def strip_cmd(text, cmd):
    """Remove \\cmd{...} including its argument (brace-matched)."""
    out, i, tag = [], 0, "\\" + cmd + "{"
    while True:
        j = text.find(tag, i)
        if j < 0:
            out.append(text[i:])
            return "".join(out)
        out.append(text[i:j])
        k, d = j + len(tag), 1
        while d:
            d += {"{": 1, "}": -1}.get(text[k], 0)
            k += 1
        out.append("\n" * text[j:k].count("\n"))
        i = k


def strip_iffalse(text):
    """Remove \\iffalse ... \\fi blocks (nested \\if...\\fi pairs inside them are matched)."""
    tok = re.compile(r"\\if[a-zA-Z]*|\\fi(?![a-zA-Z])")
    out, i = [], 0
    while True:
        j = text.find("\\iffalse", i)
        if j < 0:
            out.append(text[i:])
            return "".join(out)
        out.append(text[i:j])
        k, d = j + len("\\iffalse"), 1
        while d:
            m = tok.search(text, k)
            d += -1 if m.group(0) == "\\fi" else 1
            k = m.end()
        out.append("\n" * text[j:k].count("\n"))
        i = k


def clean_title(t):
    return re.sub(r"\s+", " ", re.sub(r"\\[a-zA-Z]+\{|[{}]|\\rev", "", t)).strip()


def topic_of(title):
    t = title.lower()
    for prefix, topic in TOPICS:
        if t.startswith(prefix.lower()):
            return topic
    return None


def collect_citations(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    tex = strip_iffalse(tex)
    tex = strip_cmd(tex, "del")
    tex = tex[tex.index("\\begin{abstract}"):tex.index("\\bibliography")]
    order, where = [], {}
    comp, topic, sub_topic, float_label = "Overview", None, None, None
    float_depth = 0
    for line in tex.split("\n"):
        m = re.search(r"\\section\*?\{(.*)\}", line)
        if m:
            title = clean_title(m.group(1))
            comp = next((v for k, v in SECTION_COMPONENT.items() if title.startswith(k)), comp)
            topic = sub_topic = None
        m = re.search(r"\\subsection\*?\{(.*)\}", line)
        if m:
            topic, sub_topic = topic_of(clean_title(m.group(1))), None
        if re.search(r"\\begin\{(table|figure)\*?\}", line):
            float_depth += 1
            float_label = None
        lab = re.search(r"\\label\{((tab|fig):[^}]*)\}", line)
        if lab and float_depth:
            float_label = lab.group(1)
        for c in re.finditer(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", line):
            for key in [k.strip() for k in c.group(1).split(",") if k.strip()]:
                if key not in where:
                    order.append(key)
                    where[key] = []
                pair = [comp, TABLE_TOPIC.get(float_label or "", topic) or "General"]
                if pair not in where[key]:
                    where[key].append(pair)
        if re.search(r"\\end\{(table|figure)\*?\}", line):
            float_depth = max(0, float_depth - 1)
    return order, where


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex", required=True)
    ap.add_argument("--bib", required=True)
    args = ap.parse_args()

    tex = open(args.tex, encoding="utf-8").read()
    bib = parse_bib(open(args.bib, encoding="utf-8").read())
    order, where = collect_citations(tex)

    missing = [k for k in order if k not in bib]
    if missing:
        print("WARNING: cited but not in .bib:", ", ".join(missing))

    ypath = os.path.join(ROOT, "data", "papers.yaml")
    old = {}
    if os.path.exists(ypath):
        for rec in yaml.safe_load(open(ypath, encoding="utf-8")) or []:
            old[rec["key"]] = rec

    records = []
    for key in order:
        if key not in bib:
            continue
        f = bib[key]["fields"]
        rec = {
            "key": key,
            "title": latex_to_text(f.get("title", "")),
            "authors": short_authors(f.get("author", "")),
            "year": int(re.sub(r"\D", "", f.get("year", "0")) or 0),
            "venue": venue_of(f),
            "links": links_of(f),
            "placements": where[key],
            "in_paper": True,
        }
        prev = old.pop(key, {})
        for k, v in prev.items():  # keep manual additions
            if k not in rec or (k == "links" and v):
                if k == "links":
                    rec["links"] = {**rec["links"], **v}
                else:
                    rec[k] = v
        records.append(rec)
    dropped = [k for k, rec in old.items() if rec.get("in_paper", True)]
    for key, rec in old.items():  # keep papers added by hand; drop papers the paper no longer cites
        if not rec.get("in_paper", True):
            records.append(rec)
    if dropped:
        print(f"Removed {len(dropped)} papers no longer cited:", ", ".join(dropped))

    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(ypath, "w", encoding="utf-8") as fh:
        yaml.safe_dump(records, fh, allow_unicode=True, sort_keys=False, width=120)
    with open(os.path.join(ROOT, "data", "references.bib"), "w", encoding="utf-8") as fh:
        fh.write("% Entries cited in the survey, in citation order. Generated by scripts/sync_from_paper.py\n\n")
        for key in order:
            if key in bib:
                fh.write(bib[key]["raw"].strip() + "\n\n")
    print(f"{len(records)} papers ({sum(r.get('in_paper', False) for r in records)} cited in the paper)")


if __name__ == "__main__":
    main()
