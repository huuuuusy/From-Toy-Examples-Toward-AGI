"""Minimal BibTeX parsing and LaTeX-to-text helpers (no third-party dependencies)."""
import re

_ACCENTS = {
    "'": {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú", "y": "ý", "c": "ć", "n": "ń", "s": "ś", "z": "ź",
          "A": "Á", "E": "É", "I": "Í", "O": "Ó", "U": "Ú", "C": "Ć", "S": "Ś", "Z": "Ź"},
    "`": {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù", "A": "À", "E": "È"},
    '"': {"a": "ä", "e": "ë", "i": "ï", "o": "ö", "u": "ü", "A": "Ä", "O": "Ö", "U": "Ü"},
    "^": {"a": "â", "e": "ê", "i": "î", "o": "ô", "u": "û"},
    "~": {"a": "ã", "n": "ñ", "o": "õ", "N": "Ñ"},
    "c": {"c": "ç", "C": "Ç", "s": "ş", "S": "Ş"},
    "v": {"c": "č", "C": "Č", "s": "š", "S": "Š", "z": "ž", "Z": "Ž", "r": "ř", "R": "Ř", "e": "ě", "n": "ň"},
    "u": {"a": "ă", "g": "ğ"},
    "H": {"o": "ő", "u": "ű"},
}
_SYMBOLS = {r"\ss": "ß", r"\o": "ø", r"\O": "Ø", r"\aa": "å", r"\AA": "Å", r"\ae": "æ", r"\l": "ł", r"\L": "Ł",
            r"\i": "i", r"\times": "×", r"\&": "&", r"\%": "%", r"\_": "_", r"\$": "$", r"\#": "#", "---": "—", "--": "–", "~": " "}


def latex_to_text(s):
    """Convert the LaTeX found in typical .bib fields to plain Unicode text."""
    if not s:
        return ""
    s = re.sub(r"\\textit\{([^{}]*)\}|\\emph\{([^{}]*)\}|\\textbf\{([^{}]*)\}",
               lambda m: next(g for g in m.groups() if g is not None), s)

    def acc(m):
        cmd, ch = m.group(1), m.group(2)
        ch = {r"\i": "i"}.get(ch, ch)
        return _ACCENTS.get(cmd, {}).get(ch, ch)

    # {\'e}, \'{e}, \'e, {\v{C}}, \v{C}
    s = re.sub(r"\{?\\([`'\"^~cvuH])\s*\{?(\\i|[A-Za-z])\}?\}?", acc, s)
    for k, v in _SYMBOLS.items():
        s = s.replace(k + "{}", v).replace("{" + k + "}", v)
    for k in sorted(_SYMBOLS, key=len, reverse=True):
        if k.startswith("\\"):
            s = re.sub(re.escape(k) + r"(?![A-Za-z])", _SYMBOLS[k], s)
        else:
            s = s.replace(k, _SYMBOLS[k])
    s = s.replace("\\,", " ")
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


def parse_bib(text):
    """Return an ordered dict key -> {'type', 'fields' (dict, raw values), 'raw' (entry text)}."""
    out = {}
    i = 0
    head = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,")
    field = re.compile(r"\s*(\w[\w-]*)\s*=\s*")
    while True:
        m = head.search(text, i)
        if not m:
            break
        typ, key = m.group(1).lower(), m.group(2)
        if typ in ("comment", "string", "preamble"):
            i = m.end()
            continue
        j = k = m.end()
        depth = 1
        while depth and k < len(text):
            depth += {"{": 1, "}": -1}.get(text[k], 0)
            k += 1
        body = text[j:k - 1]
        fields, p = {}, 0
        while True:
            fm = field.match(body, p)
            if not fm:
                break
            q = fm.end()
            if q < len(body) and body[q] == "{":
                d, r = 1, q + 1
                while d:
                    d += {"{": 1, "}": -1}.get(body[r], 0)
                    r += 1
                val = body[q + 1:r - 1]
            elif q < len(body) and body[q] == '"':
                r = body.index('"', q + 1) + 1
                val = body[q + 1:r - 1]
            else:
                r = q
                while r < len(body) and body[r] not in ",\n":
                    r += 1
                val = body[q:r].strip()
            fields[fm.group(1).lower()] = val
            p = r
            while p < len(body) and body[p] in " ,\n\t\r":
                p += 1
        out[key] = {"type": typ, "fields": fields, "raw": text[m.start():k]}
        i = k
    return out


def short_authors(raw, n=3):
    names = [a.strip() for a in re.split(r"\s+and\s+", raw.replace("\n", " ")) if a.strip()]
    others = any(a.lower() == "others" for a in names)
    names = [a for a in names if a.lower() != "others"]

    def fmt(a):
        a = latex_to_text(a)
        if "," in a:
            last, first = [x.strip() for x in a.split(",", 1)]
            return f"{first} {last}".strip()
        return a

    names = [fmt(a) for a in names]
    if len(names) > n or others:
        return ", ".join(names[:n]) + " et al."
    return ", ".join(names[:-1]) + (" and " if len(names) > 1 else "") + names[-1] if names else ""


def venue_of(fields):
    for k in ("journal", "booktitle", "publisher", "institution", "school", "howpublished"):
        if fields.get(k):
            v = latex_to_text(fields[k])
            m = re.search(r"arXiv preprint", v, re.I)
            return "arXiv" if m else v
    return ""


def links_of(fields):
    links = {}
    doi = fields.get("doi", "").strip()
    if doi:
        links["doi"] = "https://doi.org/" + re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    blob = " ".join(fields.get(k, "") for k in ("journal", "eprint", "note", "url", "howpublished"))
    m = re.search(r"(\d{4}\.\d{4,5})(v\d+)?", blob)
    if m and ("arxiv" in blob.lower() or fields.get("archiveprefix", "").lower() == "arxiv"):
        links["arxiv"] = "https://arxiv.org/abs/" + m.group(1)
    url = fields.get("url", "").strip()
    if url and "arxiv.org" not in url and "doi.org" not in url:
        links["url"] = url
    return links
