"""Konwerter stron TOiZO (HTML z MathJax) -> Markdown z zachowaniem LaTeX-a.

Użycie:  python3 -I html2md.py wejscie.html > wyjscie.md
Pomija style, skrypty, spis treści, przyciski, obrazki i „przerwy na kota”.
"""
import re
import sys
from html.parser import HTMLParser

SKIP = {"style", "script", "nav", "button", "svg", "img", "head", "title", "link", "meta"}
VOID = {"br", "img", "meta", "link"}


class Conv(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack, self.lists = [], [], []
        self.skip = 0
        self.pre = False
        self.row = self.cell = self.table_rows = self.tape = None

    def w(self, s):
        if self.cell is not None:
            self.cell.append(s)
        elif self.tape is not None:
            self.tape.append(s)
        else:
            self.out.append(s)

    def nl(self, n=1):
        if self.cell is not None or self.tape is not None:
            self.w(" ")
        else:
            self.out.append("\n" * n)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if self.skip or tag in SKIP or {"toc-toggle", "catbreak", "controls", "legend"} & set(cls):
            if tag not in VOID:
                self.skip += 1
            return
        if tag not in VOID:
            self.stack.append((tag, cls))
        if tag in ("h1", "h2", "h3", "h4"):
            self.nl(2)
            self.w("#" * int(tag[1]) + " ")
        elif tag == "p":
            self.nl(2)
        elif tag == "br":
            self.nl()
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
            self.nl()
        elif tag == "li":
            self.nl()
            ind = "  " * (len(self.lists) - 1)
            if self.lists and self.lists[-1][0] == "ol":
                self.lists[-1][1] += 1
                self.w(f"{ind}{self.lists[-1][1]}. ")
            else:
                self.w(f"{ind}- ")
        elif tag == "pre":
            self.nl(2)
            self.w("```\n")
            self.pre = True
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("b", "strong"):
            self.w("**")
        elif tag in ("i", "em"):
            self.w("*")
        elif tag == "dt":
            self.nl(2)
            self.w("**")
        elif tag == "dd":
            self.nl()
        elif tag == "summary":
            self.nl(2)
            self.w("**▸ ")
        elif tag == "table":
            self.table_rows = []
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.cell = []
        elif tag == "div" and "tape" in cls:
            self.tape = []
        elif tag == "span" and "lbl" in cls:
            self.nl(2)
            self.w("**[")
        elif tag == "span" and ("tag" in cls or "src" in cls):
            self.w("_(")
        elif tag == "span" and "pill" in cls:
            self.w("[")
        elif tag == "div" and "box" in cls:
            self.nl(2)
            self.w("> ")
        elif tag == "div" and ("step" in cls or "formula" in cls):
            self.nl(2)
        elif tag == "span" and "h" in cls and self.tape is not None:
            self.w("[")

    def handle_endtag(self, tag):
        if self.skip:
            if tag not in VOID:
                self.skip -= 1
            return
        cls = []
        while self.stack:
            t, c = self.stack.pop()
            if t == tag:
                cls = c
                break
        if tag in ("h1", "h2", "h3", "h4", "p"):
            self.nl(2)
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self.nl()
        elif tag == "pre":
            self.w("\n```")
            self.nl(2)
            self.pre = False
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("b", "strong"):
            self.w("**")
        elif tag in ("i", "em"):
            self.w("*")
        elif tag == "dt":
            self.w("**")
        elif tag == "summary":
            self.w("**")
            self.nl(2)
        elif tag in ("td", "th"):
            txt = re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "\\|")
            self.row.append(txt)
            self.cell = None
        elif tag == "tr":
            self.table_rows.append(self.row)
            self.row = None
        elif tag == "table":
            rows, self.table_rows = self.table_rows or [], None
            if rows:
                width = max(len(r) for r in rows)
                rows = [r + [""] * (width - len(r)) for r in rows]
                self.nl(2)
                self.out.append("| " + " | ".join(rows[0]) + " |\n")
                self.out.append("|" + "---|" * width + "\n")
                for r in rows[1:]:
                    self.out.append("| " + " | ".join(r) + " |\n")
                self.nl()
        elif tag == "div" and "tape" in cls:
            cells = re.sub(r"\s+", " ", "".join(self.tape)).strip()
            self.tape = None
            self.w("`" + cells + "`  ")
        elif tag == "span" and "lbl" in cls:
            self.w("]**")
            self.nl()
            self.w("> ")
        elif tag == "span" and ("tag" in cls or "src" in cls):
            self.w(")_ ")
        elif tag == "span" and "pill" in cls:
            self.w("] ")
        elif tag == "span" and "h" in cls:
            self.w("]")
        elif tag == "span" and "cap" in cls:
            self.nl()
        elif tag in ("div", "section", "article", "details", "dd"):
            self.nl(2)

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre:
            self.w(data)
        elif self.tape is not None and data.strip():
            self.w(data.strip() + " ")
        else:
            self.w(re.sub(r"\s+", " ", data))


def _expand_enc(md):
    """\\enc{...} -> \\langle ... \\rangle, także z zagnieżdżonymi klamrami (np. \\enc{M_{\\Sigma^*},M})."""
    out, i = [], 0
    while True:
        j = md.find("\\enc{", i)
        if j < 0:
            out.append(md[i:])
            return "".join(out)
        out.append(md[i:j])
        k, depth = j + 5, 1
        while k < len(md) and depth:
            depth += {"{": 1, "}": -1}.get(md[k], 0)
            k += 1
        out.append("\\langle " + md[j + 5:k - 1] + "\\rangle")
        i = k


def convert(html):
    # znacznik końca materiału (div.endmark) -> wyraźny blok w Markdownie
    html = re.sub(
        r'<div class="endmark"[^>]*><span>(.*?)<small>(.*?)</small></span></div>',
        lambda m: "<hr><p><b>" + m.group(1).strip().upper() + "</b></p><p>" + m.group(2) + "</p><hr>",
        html, flags=re.S)
    c = Conv()
    c.feed(html)
    md = "".join(c.out)
    md = md.replace("\\(", "$").replace("\\)", "$")
    # tylko \[ i \] niepoprzedzone drugim ukośnikiem (\\[4pt] to odstęp w aligned, nie wzór)
    md = re.sub(r"(?<!\\)\\\[\s*", "\n$$", md)
    md = re.sub(r"\s*(?<!\\)\\\]", "$$\n", md)
    # makra z konfiguracji MathJax rozwinięte do zwykłego LaTeX-a
    for a, b in [(r"\coRE", r"\mathrm{coRE}"), (r"\RE", r"\mathrm{RE}"), (r"\NP", r"\mathrm{NP}"), (r"\Pp", r"\mathrm{P}")]:
        md = md.replace(a, b)
    md = re.sub(r"\\R(?![a-zA-Z])", r"\\mathrm{R}", md)
    md = _expand_enc(md)
    md = re.sub(r"\\enc ?([A-Za-z])", r"\\langle \1\\rangle", md)
    md = md.replace("\\$$", "\\$ $")  # „$\$$” → „$\$ $”, żeby nie tworzyć „$$”
    md = "\n".join(l.rstrip() for l in md.split("\n"))
    md = re.sub(r"\n> *\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


if __name__ == "__main__":
    sys.stdout.write(convert(open(sys.argv[1], encoding="utf-8").read()))
