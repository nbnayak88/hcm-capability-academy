# -*- coding: utf-8 -*-
"""Builds the deck viewer, solution blueprint (docx + viewer), certifications page and workbook viewer
for the OmniGrid Talent Intelligence case. Run from the repo root after build_ti_case.py and the deck build."""
import json, os, shutil, glob
import openpyxl
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from ti_shared import *
import talent_ti as T

CHK = CASE["checked"]
LOGO = glob.glob("/root/.claude/skills/synced/*/sla-brand/assets/sla-logo-512.png")[0]

# ---------------------------------------------------------------- deck viewer
deck_dir = os.path.join(OUT, "deck")
slides = sorted(glob.glob(os.path.join(deck_dir, "slides", "s*.jpg")))
NS = len(slides)
assert NS == 60, NS
deck_body = f'''<section><p><a class="btn" href="omnigrid-ti-case-deck.pptx" download>Download .pptx</a> <a class="btn" href="omnigrid-ti-case-deck.pdf" download>Download .pdf</a></p>
<p class="note">{NS} slides, five topics, five case questions with answers, speaker notes in the .pptx. Illustrative: OmniGrid is fictional and nothing is tenant-tested.</p>
<div class="deckbar bar"><button class="btn" id="pv" type="button">Previous</button><span id="cnt">1 / {NS}</span><button class="btn" id="nx" type="button">Next</button></div>
<div style="position:relative;width:100%;max-width:960px;margin:10px auto;aspect-ratio:16/9;background:#0B0B0B;border-radius:14px;overflow:hidden"><img id="sl" alt="Slide 1" style="width:100%;height:100%;object-fit:contain;display:block" src="slides/s01.jpg"></div>
<p class="note">Use the left and right arrow keys to move between slides.</p></section>
<script>(function(){{var n={NS},i=0,im=document.getElementById('sl'),c=document.getElementById('cnt');
function go(k){{i=Math.max(0,Math.min(n-1,k));var s=('0'+(i+1)).slice(-2);im.src='slides/s'+s+'.jpg';im.alt='Slide '+(i+1);c.textContent=(i+1)+' / '+n}}
document.getElementById('pv').onclick=function(){{go(i-1)}};document.getElementById('nx').onclick=function(){{go(i+1)}};
document.addEventListener('keydown',function(e){{if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1)}});
var t=0;im.addEventListener('touchstart',function(e){{t=e.touches[0].clientX}});im.addEventListener('touchend',function(e){{var d=e.changedTouches[0].clientX-t;if(Math.abs(d)>40)go(i+(d<0?1:-1))}})}})();</script>'''
subpage("deck", "Case Deck", "Case Deck", f"{NS} slides", deck_body, "deck/index.html")

# ---------------------------------------------------------------- blueprint content (written once, used for HTML and docx)
cert_hits = len(T.CERTS)
BLOCKS = []   # ("h2", text) ("p", text) ("table", head, rows) ("bullets", [..])
def h2(t): BLOCKS.append(("h2", t))
def p(t): BLOCKS.append(("p", t))
def tb(head, rows): BLOCKS.append(("table", head, rows))
def bl(items): BLOCKS.append(("bullets", items))

h2("1. Purpose And Scope")
p("This blueprint describes how OmniGrid Utilities Ltd. (fictional) could use SAP SuccessFactors Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace to find, grow and deploy skills safely across generation, networks, retail energy and water services. It is a learning architecture. Everything is Illustrative and nothing has been tested in a tenant.")
bl([f"Four tracks: {TRACKS['A']}, {TRACKS['B']}, {TRACKS['C']}, {TRACKS['D']}, plus {TRACKS['X']}.",
    "25 design areas, 500 business requirements, 12 fit-gap needs and 8 design decisions.",
    "Out of scope: talent acquisition, payroll, pay decisions, and authorisation of field work."])
h2("2. Enterprise Context")
p("OmniGrid employs 38,000 people in 17 countries. Field authorisations are specific to network, voltage, asset and region and must survive emergencies. The competency library holds 816 items and no skills or certificate dates. These are the sixteen business personas used across the case pack.")
tb(["ID", "Persona", "Role", "Concern"], [[f"OGU-HR06-{x[0]}"] + [x[1], x[2], x[3]] for x in HUMANS])
h2("3. Products And Their Roles")
tb(["Product", "Role in the solution", "Label"], [list(x) for x in PRODUCTS])
p("Labels: Documented by SAP means described in SAP sources listed at the end. Conditional means it depends on licence, release or tenant settings. Limit noted means a documented limit applies. Governance gate means a business rule decides, not the product.")
h2("4. Design Areas By Track")
for k, name in TRACKS.items():
    rows = [[a[0], a[2], a[3]] for a in AREAS if a[1] == k]
    if rows:
        p(f"Track: {name}")
        tb(["Area", "Design area", "Outcome"], rows)
h2("5. Design Decisions")
tb(["ID", "Decision", "Reason"], [list(x) for x in DECISIONS])
h2("6. Fit-Gap")
tb(["Need", "Product", "Label", "Approach", "Note"], [list(x) for x in FITGAP])
h2("7. AI Use Cases")
p("Twelve bounded agents. Each has an autonomy level, an owner persona and a list of what it never does. No agent writes to an official profile or grants authorisation without a person.")
tb(["ID", "Agent", "Autonomy", "Owner persona", "What it does", "Never"], [[f"AIU-OGT-{u[0]}", u[1], u[2], u[3], u[5], u[6]] for u in USECASES])
h2("8. Talent Architecture Summary")
tb(["Item", "Count"], [["Consultant job families", str(len(T.FAMILIES))], ["Consultant jobs", str(len(T.FAMILIES) * len(T.GRADES))],
                         ["Competencies", str(len(T.COMPETENCIES))], ["Utility skill families", str(len(T.UFAM))], ["Utility skills", str(len(T.USKILLS))], ["Certificates and licences", str(len(T.CERTS))]])
p("See the Job Roles page and its workbook for the full taxonomy.")
h2("9. Delivery Approach (SAP Activate)")
tb(["Phase", "Focus", "Exit gate"], [list(x) for x in ACTIVATE])
h2("10. Risks, Assumptions, Issues And Dependencies")
tb(["ID", "Type", "Description", "Rating", "Response"], [list(x) for x in RAID])
h2("11. Sources")
p(f"Checked on {CHK}. SAP changes features, release dates and names; confirm the latest SAP release notes and your own tenant before you design.")
bl([f"{t}: {u}" for t, u in SOURCES])

# ---- docx
doc = Document()
sec = doc.sections[0]; sec.left_margin = sec.right_margin = Cm(2); sec.top_margin = sec.bottom_margin = Cm(2)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
for name, sz in (("Heading 1", 20), ("Heading 2", 15)):
    s = doc.styles[name]; s.font.name = "Calibri"; s.font.size = Pt(sz); s.font.bold = True; s.font.color.rgb = RGBColor(0x2B, 0x5A, 0x14)
    s.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcol); tcPr.append(sh)
hp = sec.header.paragraphs[0]; hp.add_run().add_picture(LOGO, width=Cm(1.0)); hp.add_run("  SuccessLabs Academy | OmniGrid Talent Intelligence Solution Blueprint").font.size = Pt(9)
fp = sec.footer.paragraphs[0]; r = fp.add_run("Illustrative learning architecture. OmniGrid Utilities Ltd. is fictional."); r.font.size = Pt(8)
pc = doc.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER; pc.add_run().add_picture(LOGO, width=Cm(5))
tt = doc.add_paragraph(); tt.alignment = WD_ALIGN_PARAGRAPH.CENTER; rr = tt.add_run("Solution Blueprint"); rr.font.size = Pt(28); rr.bold = True; rr.font.color.rgb = RGBColor(0x2B, 0x5A, 0x14)
ts = doc.add_paragraph(); ts.alignment = WD_ALIGN_PARAGRAPH.CENTER; ts.add_run("OmniGrid Utilities Ltd.: Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace").font.size = Pt(14)
ts2 = doc.add_paragraph(); ts2.alignment = WD_ALIGN_PARAGRAPH.CENTER; ts2.add_run(f"{CASE['sub']}\nSources checked {CHK}").font.size = Pt(10)
doc.add_page_break()
for b in BLOCKS:
    if b[0] == "h2": doc.add_heading(b[1], level=2)
    elif b[0] == "p": doc.add_paragraph(b[1])
    elif b[0] == "bullets":
        for it in b[1]: doc.add_paragraph(it, style="List Bullet")
    else:
        head, rows = b[1], b[2]
        t = doc.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
        for i, h in enumerate(head):
            c = t.rows[0].cells[i]; c.text = ""; rn = c.paragraphs[0].add_run(h); rn.bold = True; rn.font.size = Pt(9); rn.font.color.rgb = RGBColor(0xC6, 0xEE, 0x74); shade(c, "14290F")
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""; cells[i].paragraphs[0].add_run(str(v)).font.size = Pt(9)
        doc.add_paragraph()
doc_dir = os.path.join(OUT, "doc"); os.makedirs(doc_dir, exist_ok=True)
doc.save(os.path.join(doc_dir, "omnigrid-ti-solution-blueprint.docx"))

html = ['<section><p><a class="btn" href="omnigrid-ti-solution-blueprint.docx" download>Download .docx</a></p>']
for b in BLOCKS:
    if b[0] == "h2": html.append(f"<h2>{E(b[1])}</h2>")
    elif b[0] == "p": html.append(f"<p>{E(b[1])}</p>")
    elif b[0] == "bullets": html.append("<ul>" + "".join(f"<li>{E(i)}</li>" for i in b[1]) + "</ul>")
    else: html.append(table(b[1], b[2], 600))
html.append("</section>")
subpage("doc", "Solution Blueprint", "Solution Blueprint", "Read online or download", "".join(html), "doc/index.html")

# ---------------------------------------------------------------- certifications
SAPC = [
    ("Training", "THR98", "SAP SuccessFactors Platform Advanced Academy (Platform Advanced and Talent Intelligence Hub)",
     "Covers skills governance, Growth Portfolio, Team View, Opportunity Marketplace, Dynamic Teams and data protection. Audience: application consultant. THR80 Platform Introduction is the essential prerequisite; HRSF1 is recommended.", "https://training.sap.com/course/THR98", "SAP Training"),
    ("Learning journey", "Journey", "Configuring SAP SuccessFactors Platform: Advanced Topics and Talent Intelligence Hub",
     "Free guided path on SAP Learning for the same topics.", "https://learning.sap.com/learning-journeys/configuring-sap-successfactors-platform-advanced-topics", "SAP Learning"),
    ("Free course", "Course", "SAP SuccessFactors Platform Advanced and Talent Intelligence Hub Academy",
     "Free self-paced course of about seven hours or more.", "https://learning.sap.com/courses/sap-successfactors-platform-advanced-and-talent-intelligence-hub-academy", "SAP Learning"),
    ("Certification", "C_THR88", "SAP Certified - SAP SuccessFactors Learning",
     "Relevant because Learning completions feed the portfolio. Scenario-based, 2 hours, 60% pass score. SAP notes the next version should be available in mid-December 2026.", "https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-learning-management", "SAP Learning"),
    ("Partner", "SFSF-SKILLS", "Skills Integration with SAP SuccessFactors",
     "Partner integration certification for solutions that connect to the Talent Intelligence Hub and Job Profile Builder. For partners, not for OmniGrid staff.", "https://www.sap.com/documents/2026/03/cc4cb6e2-467f-0010-bca6-c68f7e60039b.html", "SAP"),
]
lk = lambda u, t: f'<a href="{u}" rel="noopener" target="_blank">{E(t)}</a>'
cert_body = (
    f'<section><p class="note"><b>No dedicated Talent Intelligence Hub certification exam was found on {CHK}.</b> The closest SAP material is the academy course THR98 and the free learning journey below. SAP changes exam codes, versions, formats and eligibility, so confirm on the SAP page before you plan or pay. SAP certifications are awarded by SAP only; this BootCamp does not award them.</p>'
    + table(["Type", "Code", "Title", "Why it matters", "SAP page"], [[a, b, c, d, lk(u, t)] for a, b, c, d, u, t in SAPC], 860) + '</section>'
    '<section><h2>OmniGrid Internal Credentials</h2><p>These are the certificates and licences that OmniGrid would load into the hub (the certificate library in the talent architecture). They are issued by regulators and OmniGrid policy, not by SAP.</p>'
    + table(["ID", "Certificate or licence", "Applies to", "What the hub shows"], [[f"CL-OGT-{i:02d}", c[0], c[1], c[3]] for i, c in enumerate(T.CERTS, 1)], 760) + '</section>')
subpage("certifications", "Certifications · Powered By PROVE", "Certifications · Powered By PROVE", "SAP training and certification for Talent Intelligence Hub", cert_body, "certifications/index.html")

# ---------------------------------------------------------------- workbook viewer
wb = openpyxl.load_workbook(os.path.join(OUT, "omnigrid-ti-delivery-workbook.xlsx"), data_only=True)
data = {}
for ws in wb.worksheets:
    rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if any(x != "" for x in r)]
    data[ws.title] = {"head": rows[0], "rows": rows[1:]}
reqs = read_reqs()
assert len(data["Requirements"]["rows"]) == len(reqs), (len(data["Requirements"]["rows"]), len(reqs))
dl = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
counts = " · ".join(f"{k} {len(v['rows'])}" for k, v in data.items() if k not in ("Traceability",))
wb_body = f'''<section><p><a class="btn" href="../omnigrid-ti-delivery-workbook.xlsx" download>Download .xlsx</a></p><p class="note">All sheets of the delivery workbook. {E(counts)}. Illustrative.</p>
<div id="tabs" class="bar" role="tablist"></div>
<div class="bar" style="margin-top:8px"><input id="q" type="search" placeholder="Search this sheet" aria-label="Search this sheet" style="flex:1;min-width:160px;padding:8px;border-radius:8px;border:1px solid #bbb"><button class="btn" id="csv" type="button">Download this sheet (.csv)</button></div>
<p id="info" class="note"></p><div class="x"><table id="t" style="min-width:700px"><thead></thead><tbody></tbody></table></div>
<div class="bar"><button class="btn" id="pv" type="button">Previous</button><span id="pg" style="font-weight:700"></span><button class="btn" id="nx" type="button">Next</button></div></section>
<script id="wbdata" type="application/json">{dl}</script>
<script>(function(){{var D=JSON.parse(document.getElementById('wbdata').textContent),names=Object.keys(D),cur=names[0],page=0,sort=-1,asc=true,PS=40,q='';
var tabs=document.getElementById('tabs');names.forEach(function(n){{var b=document.createElement('button');b.type='button';b.className='btn';b.textContent=n;b.onclick=function(){{cur=n;page=0;sort=-1;q='';document.getElementById('q').value='';draw()}};tabs.appendChild(b)}});
function rowsNow(){{var s=D[cur],r=s.rows.slice();if(q){{var k=q.toLowerCase();r=r.filter(function(x){{return x.join(' ').toLowerCase().indexOf(k)>-1}})}}
if(sort>-1)r.sort(function(a,b){{var x=a[sort],y=b[sort],nx=parseFloat(x),ny=parseFloat(y);var c=(!isNaN(nx)&&!isNaN(ny))?nx-ny:String(x).localeCompare(String(y));return asc?c:-c}});return r}}
function draw(){{var s=D[cur],r=rowsNow(),pages=Math.max(1,Math.ceil(r.length/PS));page=Math.min(page,pages-1);
Array.prototype.forEach.call(tabs.children,function(b){{b.setAttribute('aria-pressed',b.textContent===cur)}});
var th=document.querySelector('#t thead');th.innerHTML='';var tr=document.createElement('tr');s.head.forEach(function(h,i){{var c=document.createElement('th');c.scope='col';c.style.cursor='pointer';c.textContent=h+(sort===i?(asc?' \\u25B2':' \\u25BC'):'');c.onclick=function(){{if(sort===i)asc=!asc;else{{sort=i;asc=true}}draw()}};tr.appendChild(c)}});th.appendChild(tr);
var tbody=document.querySelector('#t tbody');tbody.innerHTML='';r.slice(page*PS,page*PS+PS).forEach(function(x){{var t=document.createElement('tr');x.forEach(function(v){{var c=document.createElement('td');c.textContent=v;t.appendChild(c)}});tbody.appendChild(t)}});
document.getElementById('info').textContent=r.length+' rows of '+s.rows.length+' in '+cur;document.getElementById('pg').textContent=(page+1)+' / '+pages;
document.getElementById('pv').disabled=page===0;document.getElementById('nx').disabled=page>=pages-1}}
document.getElementById('pv').onclick=function(){{page--;draw()}};document.getElementById('nx').onclick=function(){{page++;draw()}};
document.getElementById('q').oninput=function(e){{q=e.target.value;page=0;draw()}};
document.getElementById('csv').onclick=function(){{var s=D[cur],all=[s.head].concat(rowsNow());var t=all.map(function(r){{return r.map(function(v){{return '"'+String(v).replace(/"/g,'""')+'"'}}).join(',')}}).join('\\n');var a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\\ufeff'+t],{{type:'text/csv'}}));a.download=cur.replace(/ /g,'-').toLowerCase()+'.csv';a.click()}};
draw()}})();</script>'''
subpage("workbook", "Delivery Workbook", "Delivery Workbook", "Every sheet, searchable", wb_body, "workbook/index.html")

if __name__ == "__main__":
    print("deck", NS, "doc blocks", len(BLOCKS), "workbook sheets", len(data))
