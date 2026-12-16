# -*- coding: utf-8 -*-
"""Shared helpers for the OmniGrid Talent Intelligence case builders. Run from the repo root."""
import csv, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_ti import *

E = html.escape
unesc = html.unescape
ROOT = os.getcwd()
HR06 = os.path.join(ROOT, "HR06-ALM6-Architecting-Continuous-Learning-Mobility")
UT = os.path.join(HR06, "10-HR06-UT-utilities", "05-Ultimate", "bootcamp")
SRC = os.path.join(UT, "omnigrid-learning-mobility")      # reference case, read only
OUT = os.path.join(UT, CASE["slug"])
HUB = os.path.join(HR06, "learning-mobility-sectors", "index.html")
src = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()

# personas are read at runtime from the reference case page, never retyped
_ctx = re.search(r'<details class="s" id="context"[\s\S]*?</details>', src).group(0)
_rows = re.findall(r"<tr><td>(OGU-HR06-[PA]\d\d)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>", _ctx)
PERSONAS = [(i.split("-")[-1], unesc(n), unesc(r), unesc(c)) for i, n, r, c in _rows]
HUMANS = [p for p in PERSONAS if p[0].startswith("P")]
AGENTS = [p for p in PERSONAS if p[0].startswith("A")]
PD = {p[0]: p for p in PERSONAS}
assert len(HUMANS) == 16 and len(AGENTS) == 4, (len(HUMANS), len(AGENTS))

_nav = re.search(r'<nav aria-label="BootCamp pages">[\s\S]*?</nav>', src).group(0)
_links = re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', _nav)
LEVEL_LINKS = _links[:7]                                  # BootCamp home .. Ultimate, as written on the case page (depth 0)
PAGES = [("Case pack", "index.html"), ("Job Roles", "job-roles/index.html"), ("Certifications", "certifications/index.html"),
         ("Deck", "deck/index.html"), ("Document", "doc/index.html"), ("Workbook", "workbook/index.html"),
         ("Requirements", "requirements/index.html"), ("AI Prompts", "ai-codex/index.html"), ("AI Skills", "ai-skills/index.html")]

def nav_html(depth, current=None):
    """depth 0 = case page, 1 = a page inside a sub-folder. current = href of this page from the case root."""
    up = "../" * depth
    out = [f'<a href="{up}{h}">{E(t)}</a>' for h, t in LEVEL_LINKS]
    for t, h in PAGES:
        href = ("index.html" if depth else h) if h == current else up + h
        if h == current:
            out.append(f'<a href="{href}" aria-current=page>{E(t)}</a>')
        else:
            out.append(f'<a href="{href}">{E(t)}</a>')
    return '<nav aria-label="BootCamp pages">' + "".join(out) + "</nav>"

HEAD = src[:src.index("<main>")].replace("<title>OmniGrid Utilities Ltd. | SuccessLabs Academy</title>", f"<title>{E(CASE['title'])} | SuccessLabs Academy</title>")
TAIL = src[src.rindex("</main>"):]
SAP_ASIDE = (f'<aside class="sap"><b>SAP dates.</b> As checked on {CASE["checked"]}: SAP changes features, release dates and names. Confirm the latest SAP release notes and your own tenant before you design. '
             + " · ".join(f'<a href="{u}" rel="noopener" target="_blank">{E(t)}</a>' for t, u in SOURCES[:3]) + "</aside>")

def table(head, rows, minw=600):
    h = "".join(f'<th scope="col">{E(x)}</th>' for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c if str(c).startswith('<') else E(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="x"><table style="min-width:{minw}px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def subpage(folder, title, h1, sub, body, current):
    """Write OUT/<folder>/index.html with the case shell (depth 1)."""
    d = os.path.join(OUT, folder); os.makedirs(d, exist_ok=True)
    h = HEAD.replace(f"<title>{E(CASE['title'])} | SuccessLabs Academy</title>", f"<title>{E(title)} | SuccessLabs Academy</title>")
    h = h.replace('href="../../../../../index.html"', 'href="../../../../../../index.html"').replace('href="../../../../learning-mobility-sectors/index.html"', 'href="../../../../../learning-mobility-sectors/index.html"')
    main = f'<main><h1>{E(h1)}</h1><p class="sub">{E(sub)}</p>{nav_html(1, current)}{SAP_ASIDE}{body}'
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h + main + TAIL)

def read_reqs():
    with open(os.path.join(OUT, "business-requirements.csv"), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
