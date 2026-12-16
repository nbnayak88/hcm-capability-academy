# -*- coding: utf-8 -*-
"""Run AFTER case_standard.py. The standardiser does not know the ELIM5 section and moves it down;
this puts it second (beginner-first) and renumbers cards, hero buttons and section badges. Safe to re-run."""
import re, sys
ORDER = ["context", "elim5", "architecture", "story", "fitgap", "requirements", "business", "casestudy", "delivery", "resources", "lime12", "levels", "next", "sources"]
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
def take(pattern_for, text, ids=None):
    blocks = {}
    for sid in (ids or ORDER):
        m = re.search(pattern_for(sid), text)
        if not m: raise SystemExit(f"missing {sid}")
        blocks[sid] = m.group(0)
    return blocks
# hero buttons
ct = re.search(r'<div class="ctas">([\s\S]*?)</div>', t)
BIDS = [s for s in ORDER if s != "sources"]   # the standardiser gives no hero button to Sources
btn = take(lambda s: rf'<a class="btn" href="#{s}">[\s\S]*?</a>', ct.group(1), BIDS)
new_ct = "".join(btn[s] for s in BIDS)
t = t.replace(ct.group(0), f'<div class="ctas">{new_ct}</div>', 1)
# nav cards (the first cards block that holds href="#context")
cd = re.search(r'<div class="cards">((?:<a class="card" href="#[a-z0-9]+">[\s\S]*?</a>)+)</div>', t)
cards = take(lambda s: rf'<a class="card" href="#{s}">[\s\S]*?</a>', cd.group(1))
t = t.replace(cd.group(0), '<div class="cards">' + "".join(cards[s] for s in ORDER) + "</div>", 1)
# sections
secs = take(lambda s: rf'<details class="s" id="{s}"[\s\S]*?</details>', t)
first = t.index(secs[ORDER[0]]) if secs[ORDER[0]] in t else None
for s in ORDER: t = t.replace(secs[s], "@@" + s + "@@", 1)
t = re.sub(r"(@@[a-z0-9]+@@)+", lambda m: "@@ORDER@@", t, count=1)
t = t.replace("@@ORDER@@", "".join(secs[s] for s in ORDER), 1)
# renumber
def renum_cn(block_html, i): return re.sub(r'(<span class="sla-cn">)\d\d\.', rf"\g<1>{i:02d}.", block_html)
for i, s in enumerate(ORDER, 1):
    t = re.sub(rf'(<a class="(?:btn|card)" href="#{s}"><span class="k"?>?[\s\S]*?<span class="sla-cn">)\d\d\.', rf"\g<1>{i:02d}.", t, count=2) if False else t
for i, s in enumerate(ORDER, 1):
    t = re.sub(rf'(<a class="btn" href="#{s}"><span class="sla-cn">)\d\d\.', rf"\g<1>{i:02d}.", t, count=1)
    t = re.sub(rf'(<a class="card" href="#{s}"><span class="k"><span class="sla-cn">)\d\d\.', rf"\g<1>{i:02d}.", t, count=1)
    t = re.sub(rf'(<details class="s" id="{s}"[^>]*><summary><span class="sla-num" aria-hidden="true">)\d\d(</span><span class="sr-only">Section )\d\d(: )', rf"\g<1>{i:02d}\g<2>{i:02d}\g<3>", t, count=1)
open(p, "w", encoding="utf-8").write(t)
print("ordered", p)
