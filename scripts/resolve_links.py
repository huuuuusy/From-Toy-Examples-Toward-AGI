"""Fill missing DOI / arXiv links in data/papers.yaml by title lookup.

Usage:
    python scripts/resolve_links.py [--mailto you@example.com] [--limit N]

Crossref is queried for entries without a DOI; arXiv is queried for arXiv-only entries and as a fallback.
A match is accepted only when the normalized titles agree (similarity >= 0.93) and,
when available, the publication year differs by at most one. Existing links are never overwritten.
"""
import argparse
import difflib
import json
import os
import re
import time
import urllib.parse
import urllib.request

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YPATH = os.path.join(ROOT, "data", "papers.yaml")


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def similar(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "survey-resource-linker/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def crossref(rec, mailto):
    q = urllib.parse.quote(f"{rec['title']} {rec['authors'].split(',')[0]}")
    url = f"https://api.crossref.org/works?rows=5&query.bibliographic={q}"
    if mailto:
        url += "&mailto=" + urllib.parse.quote(mailto)
    for it in json.loads(get(url))["message"]["items"]:
        title = (it.get("title") or [""])[0]
        year = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        if it.get("type") in ("peer-review", "component", "posted-content") and "arxiv" not in rec["venue"].lower():
            continue
        if similar(title, rec["title"]) >= 0.93 and (not year or not rec["year"] or abs(year - rec["year"]) <= 1):
            return "https://doi.org/" + it["DOI"]
    return None


def arxiv(rec):
    q = urllib.parse.quote(f'ti:"{rec["title"]}"')
    txt = get(f"https://export.arxiv.org/api/query?search_query={q}&max_results=5")
    for entry in re.findall(r"<entry>(.*?)</entry>", txt, re.S):
        title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", entry, re.S).group(1))
        aid = re.search(r"<id>https?://arxiv.org/abs/([^<v]+)", entry)
        if aid and similar(title, rec["title"]) >= 0.93:
            return "https://arxiv.org/abs/" + aid.group(1)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mailto", default="")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    recs = yaml.safe_load(open(YPATH, encoding="utf-8"))
    done = 0
    for rec in recs:
        links = rec.setdefault("links", {}) or {}
        rec["links"] = links
        if links.get("doi") or links.get("arxiv"):
            continue
        if args.limit and done >= args.limit:
            break
        done += 1
        try:
            if "arxiv" in rec["venue"].lower():
                link = arxiv(rec)
                time.sleep(3)
                if link:
                    links["arxiv"] = link
            else:
                link = crossref(rec, args.mailto)
                if link:
                    links["doi"] = link
                else:  # conference papers without DOIs (NeurIPS, ICML, ICLR) usually have an arXiv version
                    link = arxiv(rec)
                    time.sleep(3)
                    if link:
                        links["arxiv"] = link
        except Exception as e:  # network errors: leave the entry for the next run
            print("  !", rec["key"], e)
            continue
        print(("ok  " if link else "--  ") + rec["key"])
    with open(YPATH, "w", encoding="utf-8") as fh:
        yaml.safe_dump(recs, fh, allow_unicode=True, sort_keys=False, width=120)
    n = sum(1 for r in recs if r["links"].get("doi") or r["links"].get("arxiv"))
    print(f"{n}/{len(recs)} papers have a DOI or arXiv link")


if __name__ == "__main__":
    main()
