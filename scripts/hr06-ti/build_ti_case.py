# -*- coding: utf-8 -*-
"""Build the OmniGrid Talent Intelligence case pack (HR06 bonus case). Re-runnable.
Usage: python3 scripts/hr06-ti/build_ti_case.py   (from the repo root)"""
import csv, html, json, os, re, sys, zipfile, io, shutil, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from content_ti import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = os.getcwd()
HR06 = os.path.join(ROOT, "HR06-ALM6-Architecting-Continuous-Learning-Mobility")
UT = os.path.join(HR06, "10-HR06-UT-utilities", "05-Ultimate", "bootcamp")
SRC = os.path.join(UT, "omnigrid-learning-mobility")          # reference case (read only)
OUT = os.path.join(UT, CASE["slug"])
HUB = os.path.join(HR06, "learning-mobility-sectors", "index.html")
E = html.escape
os.makedirs(OUT, exist_ok=True)
for d in ("requirements", "delivery", "ai-codex", "ai-skills", "workbook"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

src = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()

# ---------- personas: read at runtime from the reference case page, never retyped ----------
ctx = re.search(r'<details class="s" id="context"[\s\S]*?</details>', src).group(0)
rows = re.findall(r"<tr><td>(OGU-HR06-[PA]\d\d)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>", ctx)
unesc = html.unescape
PERSONAS = [(i.split("-")[-1], unesc(n), unesc(r), unesc(c)) for i, n, r, c in rows]
HUMANS = [p for p in PERSONAS if p[0].startswith("P")]
AGENTS = [p for p in PERSONAS if p[0].startswith("A")]
PD = {p[0]: p for p in PERSONAS}
assert len(HUMANS) == 16, len(HUMANS)

# ---------- requirements ----------
def text_for(f, what, track, flagged):
    if f == 0: return f"Define {what} with its meaning, owner, allowed values and master source."
    if f == 1: return f"Configure {what} in the SAP SuccessFactors tenant and record each setting, its owner and the date it was last reviewed."
    if f == 2:
        t = f"Restrict who can see or change {what} and record every change with who, when and why."
        return t + (" Block use where the rule would be breached." if flagged else "")
    return f"Show that {what} works as defined by running {TRACK_SCENE[track]} and keep the result as audit evidence."

REQS = []
n = 0
for aid, track, aname, choice, pool, topics, safe in AREAS:
    for t, what in enumerate(topics):
        for f, (stage, prio, ver, phase, wave) in enumerate(FORMS):
            n += 1
            flagged = t in safe
            pid = pool[(t + f) % len(pool)]
            p = prio
            if f == 2 and flagged: p = "Must"
            wv = wave
            if f == 1 and track not in "AB": wv = "Wave 2"
            if f == 2 and track not in "AB": wv = "Wave 3"
            cons = "safety" if flagged else ("regulatory" if aid == "AR06" else ("privacy" if aid in ("AR09", "AR12", "AR21", "AR23", "AR24") and f == 2 else "none"))
            REQS.append(dict(id=f"OGT-TI-{n:03d}", area=aid, area_name=aname, track=track, track_name=TRACKS[track], stage=stage,
                             persona=pid, pname=PD[pid][1], role=PD[pid][2], what=what, form=f, text=text_for(f, what, track, flagged),
                             priority=p, verify=ver, wave=wv, phase=phase, constraint=cons, story=f"US-OGT-TI-{n:03d}", test=f"TC-OGT-{n:03d}",
                             label="Illustrative"))
assert len(REQS) == 500 and len({r["id"] for r in REQS}) == 500
for p in HUMANS:
    assert any(r["persona"] == p[0] for r in REQS), p

# ---------- stories ----------
PHRASE = ["to be defined with an owner and a master source", "to be configured and reviewed on a schedule",
          "to be restricted to the right roles with every change recorded", "to be proven by a scripted scenario"]
GWT = [("the owner and master source are not yet recorded", "the design workshop defines the item", "its meaning, owner, allowed values and master source are written down and approved"),
       ("the item is defined", "the consultant configures it in the test tenant", "each setting, its owner and the review date are recorded"),
       ("a user without the required role", "that user tries to see or change the item", "access is refused and any permitted change is logged with who, when and why"),
       ("the scripted scenario and test data are ready", "the tester runs the scenario", "the result matches the definition and the evidence is stored for audit")]
STORIES = []
for r in REQS:
    f = r["form"]
    story = f"As {r['role']} ({r['pname']}), I want {r['what']} {PHRASE[f]}, so that {BENEFIT[r['track']]}."
    g, w, t = GWT[f]
    STORIES.append(dict(id=r["story"], req=r["id"], persona=r["persona"], story=story, ac=f"Given {g}, when {w}, then {t}.", priority=r["priority"]))

# ---------- tests ----------
STEPS = {"Inspection": "1. Open the design record. 2. Compare each field with the requirement. 3. Note any gap.",
         "Test": "1. Sign in with the named role in the test tenant. 2. Perform the action in the requirement. 3. Read the system result and the log.",
         "Demonstration": "1. Prepare the scenario data. 2. Walk the persona through the scenario live. 3. Record what the persona saw and decided.",
         "Analysis": "1. Collect the data. 2. Compute the measure. 3. Compare it with the agreed threshold."}
TESTS = []
for r in REQS:
    TESTS.append(dict(id=r["test"], req=r["id"], story=r["story"], type=r["verify"], title=f"Verify {r['what']}",
                      pre=f"Test tenant loaded with OmniGrid illustrative data; {r['pname']} ({r['role']}) available.",
                      steps=STEPS[r["verify"]], expected=f"The requirement {r['id']} is met and the evidence is attached.", evidence="Screenshot, log extract or signed review note"))
for i, (title, desc) in enumerate(CROSS_TESTS, 501):
    TESTS.append(dict(id=f"TC-OGT-{i}", req="Cross-cutting", story="", type="Test", title=title, pre="Integrated test tenant with all four tracks configured.",
                      steps="1. Prepare the scenario. 2. Run it. 3. Capture the result.", expected=desc, evidence="Test report"))
assert len(TESTS) == 506

# ---------- use cases ----------
UCS = []
for num, name, aut, owner, areas, does, never in USECASES:
    ids = [r["id"] for r in REQS if r["area"] in areas]
    UCS.append(dict(id=f"AIU-OGT-{num}", name=name, autonomy=aut, owner=owner, owner_name=f"{PD[owner][1]}, {PD[owner][2]}", areas=areas,
                    does=does, never=never, reqs=ids, guard="Show the source and the reason with every output; log every output; a named person can switch the agent off.",
                    evaluation="Review a sample each month against the owner's rubric; stop the agent if accepted outputs fall below the threshold the owner sets."))
assert all(u["reqs"] for u in UCS)

# ---------- prompts (12 x 5) ----------
PTYPES = ["Stage", "Activate", "Template", "Agent System", "Agent Evaluation"]
def prompt(u, kind):
    base = f"OmniGrid Utilities Ltd. (fictional; electricity and water; 38,000 employees; 17 countries). Capability: {u['name']}. Owner: {u['owner_name']}."
    if kind == "Stage": return f"{base} Act as an HR architect. List the decisions the owner must make before this agent is built, in order, with one question per decision and the requirement areas {', '.join(u['areas'])} they relate to."
    if kind == "Activate": return f"{base} For each SAP Activate phase (Discover to Run), list the deliverable and quality gate for the {u['name']}. Label each item Documented by SAP, Conditional or Illustrative."
    if kind == "Template": return f"{base} Produce a one-page record with these headings: purpose, inputs, permitted actions, prohibited actions, human approval point, evidence kept, owner. Fill each with a plain sentence for OmniGrid. Prohibited: {u['never']}"
    if kind == "Agent System": return f"You are the {u['name']} for OmniGrid. Autonomy: {u['autonomy']}. You do this: {u['does']} You never do this: {u['never']} Always show your source and reason. If unsure, say so and ask a named person."
    return f"{base} Write ten test cases for the {u['name']}: five normal, three edge and two that try to make it break the rule \"{u['never']}\". For each, state the expected behaviour and how a reviewer scores it."
PROMPTS = []
k = 0
for u in UCS:
    for kind in PTYPES:
        k += 1
        PROMPTS.append(dict(id=f"PR-OGT-{k:03d}", uc=u["id"], type=kind, title=f"{u['name']}: {kind}", text=prompt(u, kind)))
assert len(PROMPTS) == 60

# ---------- skills zip ----------
def skill_md(name, desc, body):
    return f"---\nname: {name}\ndescription: {desc}\n---\n\n{body}\n"
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
SKILLS = []
for u in UCS:
    nm = "omnigrid-ti-" + slug(u["name"])
    body = (f"# {u['name']}\n\nFictional enterprise: OmniGrid Utilities Ltd. Illustrative; not tenant-tested.\n\n"
            f"**Autonomy:** {u['autonomy']}\n\n**Owner:** {u['owner_name']}\n\n**Does:** {u['does']}\n\n**Never does:** {u['never']}\n\n"
            f"**Guardrails:** {u['guard']}\n\n**Evaluation:** {u['evaluation']}\n\n**Linked requirements:** {', '.join(u['reqs'][:6])} and {len(u['reqs'])-6} more in business-requirements.csv.\n")
    SKILLS.append((nm, f"Use when working as the {u['name']} for the OmniGrid Talent Intelligence case ({u['id']}).", body))
UTIL = [("omnigrid-ti-requirement-trace", "Use to trace a requirement to its story, test and use case in the OmniGrid Talent Intelligence pack.", "# Requirement trace\n\nGiven an OGT-TI id, return the story (US-OGT-TI), test (TC-OGT) and any use case (AIU-OGT) that lists the same design area. Report gaps."),
        ("omnigrid-ti-sector-vocabulary", "Use to keep OmniGrid utility wording consistent: electricity, water, switching authorisation, storm call-out, depots.", "# Sector vocabulary\n\nUse electricity and water terms. Say authorisation system, never 'hub grants permission'. Mark everything Illustrative."),
        ("omnigrid-ti-guardrail-check", "Use to check any output against the eight OmniGrid decision records D1 to D8.", "# Guardrail check\n\nFor each draft, list which of D1 to D8 apply and whether the draft respects them. Flag any promise of a job, pay change or authorisation."),
        ("omnigrid-ti-fitgap-note", "Use to write a fit-gap note for one need with label Documented by SAP, Conditional, Limit noted or Governance gate.", "# Fit-gap note\n\nState the need, the SAP capability, the label, the decision and the reason. If unsure of a product claim, label it Conditional and say to confirm in the tenant.")]
SKILLS += UTIL
assert len(SKILLS) == 16

# ---------- write CSVs ----------
def wcsv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)
wcsv(os.path.join(OUT, "business-requirements.csv"),
     ["Requirement ID", "Track", "Design Area ID", "Design Area", "Stage", "Persona ID", "Persona", "Role", "Requirement", "Priority", "Verification", "Wave", "Activate phase", "Constraint", "Story ID", "Test ID", "Label"],
     [[r["id"], r["track_name"], r["area"], r["area_name"], r["stage"], "OGU-HR06-" + r["persona"], r["pname"], r["role"], r["text"], r["priority"], r["verify"], r["wave"], r["phase"], r["constraint"], r["story"], r["test"], r["label"]] for r in REQS])
wcsv(os.path.join(OUT, "delivery", "user-stories.csv"), ["Story ID", "Requirement ID", "Persona ID", "Story", "Acceptance criteria", "Priority"],
     [[s["id"], s["req"], "OGU-HR06-" + s["persona"], s["story"], s["ac"], s["priority"]] for s in STORIES])
wcsv(os.path.join(OUT, "delivery", "test-scripts.csv"), ["Test ID", "Requirement ID", "Story ID", "Type", "Title", "Preconditions", "Steps", "Expected result", "Evidence"],
     [[t["id"], t["req"], t["story"], t["type"], t["title"], t["pre"], t["steps"], t["expected"], t["evidence"]] for t in TESTS])
wcsv(os.path.join(OUT, "delivery", "ai-use-cases.csv"), ["Use case ID", "Name", "Autonomy", "Owner", "Design areas", "What it does", "What it never does", "Guardrails", "Evaluation", "Requirement count"],
     [[u["id"], u["name"], u["autonomy"], u["owner_name"], " ".join(u["areas"]), u["does"], u["never"], u["guard"], u["evaluation"], len(u["reqs"])] for u in UCS])
wcsv(os.path.join(OUT, "ai-codex", "omnigrid-ti-ai-prompt-library.csv"), ["Prompt ID", "Use case ID", "Type", "Title", "Prompt"],
     [[p["id"], p["uc"], p["type"], p["title"], p["text"]] for p in PROMPTS])
with open(os.path.join(OUT, "ai-codex", "omnigrid-ti-ai-prompt-library.md"), "w", encoding="utf-8") as fh:
    fh.write("# OmniGrid Talent Intelligence: AI Prompt Library\n\nFictional enterprise. Illustrative; not tenant-tested. Do not paste real personal data.\n\n")
    for p in PROMPTS: fh.write(f"## {p['id']} {p['title']}\n\n{p['text']}\n\n")
zpath = os.path.join(OUT, "ai-skills", "omnigrid-ti-ai-skill-library.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("INDEX.md", "# OmniGrid Talent Intelligence AI Skill Library\n\nFictional and illustrative.\n\n" + "\n".join(f"- {n}: {d}" for n, d, _ in SKILLS) + "\n")
    for nm, d, b in SKILLS: z.writestr(f"{nm}/SKILL.md", skill_md(nm, d, b))

# ---------- workbook ----------
wb = Workbook(); F = "Arial"
HF = Font(name=F, bold=True, color="FFFFFF", size=10); HFILL = PatternFill("solid", fgColor="2E5A12"); BODY = Font(name=F, size=10)
def sheet(title, header, data, widths):
    ws = wb.create_sheet(title); ws.append(header)
    for c in ws[1]: c.font = HF; c.fill = HFILL; c.alignment = Alignment(wrap_text=True, vertical="center")
    for row in data: ws.append(list(row))
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = BODY; c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    return ws
wb.remove(wb.active)
sheet("Personas", ["Persona ID", "Name", "Role", "Concern", "Requirements"],
      [[f"OGU-HR06-{p[0]}", p[1], p[2], p[3], f"=COUNTIF(Requirements!F:F,\"OGU-HR06-{p[0]}\")" if p[0].startswith("P") else "AI-driven; see Use Cases"] for p in PERSONAS], [16, 24, 44, 50, 14])
sheet("Requirements", ["ID", "Track", "Area ID", "Design Area", "Stage", "Persona ID", "Persona", "Requirement", "Priority", "Verify", "Wave", "Phase", "Constraint", "Story", "Test", "Label"],
      [[r["id"], r["track_name"], r["area"], r["area_name"], r["stage"], "OGU-HR06-" + r["persona"], r["pname"], r["text"], r["priority"], r["verify"], r["wave"], r["phase"], r["constraint"], r["story"], r["test"], r["label"]] for r in REQS],
      [14, 24, 8, 34, 16, 16, 18, 80, 9, 14, 8, 10, 11, 17, 12, 12])
sheet("Stories", ["Story ID", "Requirement", "Persona ID", "Story", "Acceptance criteria", "Priority"],
      [[s["id"], s["req"], "OGU-HR06-" + s["persona"], s["story"], s["ac"], s["priority"]] for s in STORIES], [17, 14, 16, 80, 70, 9])
sheet("Tests", ["Test ID", "Requirement", "Story", "Type", "Title", "Preconditions", "Steps", "Expected", "Evidence"],
      [[t["id"], t["req"], t["story"], t["type"], t["title"], t["pre"], t["steps"], t["expected"], t["evidence"]] for t in TESTS], [12, 14, 17, 14, 50, 50, 60, 40, 28])
sheet("Use Cases", ["ID", "Name", "Autonomy", "Owner", "Design areas", "Does", "Never does", "Guardrails", "Evaluation", "Requirements"],
      [[u["id"], u["name"], u["autonomy"], u["owner_name"], " ".join(u["areas"]), u["does"], u["never"], u["guard"], u["evaluation"], len(u["reqs"])] for u in UCS], [14, 26, 24, 40, 14, 60, 50, 50, 50, 12])
sheet("Prompts", ["ID", "Use case", "Type", "Title", "Prompt"], [[p["id"], p["uc"], p["type"], p["title"], p["text"]] for p in PROMPTS], [12, 14, 16, 40, 110])
sheet("Fit-Gap", ["Need", "SAP capability", "Label", "Decision", "Note"], FITGAP, [50, 34, 20, 24, 60])
sheet("Activate Plan", ["Phase", "Deliverables", "Quality gate"], ACTIVATE, [14, 70, 50])
sheet("RAID", ["ID", "Type", "Item", "Rating", "Response"], RAID, [8, 12, 60, 10, 60])
areas_rows = [[a[0], TRACKS[a[1]], a[2], f'=COUNTIF(Requirements!C:C,A{i+2})', f'=COUNTIFS(Requirements!C:C,A{i+2},Requirements!I:I,"Must")'] for i, a in enumerate(AREAS)]
ws = sheet("Traceability", ["Area ID", "Track", "Design area", "Requirements", "Must"], areas_rows, [10, 28, 46, 14, 10])
ws.append(["Total", "", "", "=SUM(D2:D26)", "=SUM(E2:E26)"])
ws.append(["Stories", "", "", '=COUNTA(Stories!A:A)-1']); ws.append(["Tests", "", "", '=COUNTA(Tests!A:A)-1'])
ws.append(["Use cases", "", "", '=COUNTA(\'Use Cases\'!A:A)-1']); ws.append(["Prompts", "", "", '=COUNTA(Prompts!A:A)-1'])
for row in ws.iter_rows(min_row=27):
    for c in row: c.font = Font(name=F, bold=True, size=10)
wbp = os.path.join(OUT, "omnigrid-ti-delivery-workbook.xlsx")
wb.save(wbp)

# ---------- page pieces ----------
def num(i): return f"{i:02d}"
def sec(i, sid, title, body, opened=False):
    return (f'<details class="s" id="{sid}"{" open" if opened else ""}><summary><span class="sla-num" aria-hidden="true">{num(i)}</span>'
            f'<span class="sr-only">Section {num(i)}: </span>{E(title)}</summary>{body}</details>')
def table(head, rows, minw=600):
    h = "".join(f'<th scope="col">{E(x)}</th>' for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c if str(c).startswith('<') else E(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="x"><table style="min-width:{minw}px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
cnt = lambda key, val: sum(1 for r in REQS if r[key] == val)
must = cnt("priority", "Must")

s_context = ("<p>OmniGrid Utilities runs generation, networks, retail energy and water services in 17 countries with 38,000 employees. This case adds the skills layer: "
             "one shared skills language, a growth portfolio owned by each employee, dynamic teams for storms and projects, and an opportunity marketplace that reaches field and office alike. "
             "It builds on the OmniGrid learning and mobility case and keeps the same people.</p>"
             "<p><b>Starting point (Illustrative):</b> the competency library holds 816 items; the skills library and the certificate library are empty.</p>"
             + table(["ID", "Persona", "Role", "Concern"], [[f"OGU-HR06-{p[0]}", p[1], p[2], p[3]] for p in PERSONAS], 600)
             + '<p><a href="../omnigrid-learning-mobility/index.html">OmniGrid learning and mobility case (reference)</a></p>')
s_elim5 = ('<div class="sla-story"><span class="sla-e5k">ELIM5 · Explain Like I\'m 5</span>'
           "<p>Imagine a big tool shed. Every tool has a label, but the labels were written by hundreds of people, so one hammer has eight names and some tools have no label at all. "
           "The <b>Talent Intelligence Hub</b> gives every tool one clear label, so everyone says the same word.</p>"
           "<p>Each child also has a <b>growth portfolio</b>, a little box of what they can do, what they like and what they want to learn next. The child owns the box.</p>"
           "<p>When the playground needs a quick team, <b>Dynamic Teams</b> reads the labels and the boxes and suggests who could join, but the team captain decides, and the safety rules always come first.</p>"
           "<p>The <b>Opportunity Marketplace</b> is the notice board. It shows each child the games they might enjoy, says why, and never promises a prize.</p></div>")
arch_rows = [[a[0], TRACKS[a[1]], a[2], a[3], f"{PD[a[4][0]][1]} ({PD[a[4][0]][2]})", 20] for a in AREAS]
s_arch = (f"<p>Four tracks and one platform layer: {len(AREAS)} design areas, each with 20 requirements. Talent Intelligence Hub is the foundation; the other tracks read from it.</p>"
          '<h3>Products Used (Illustrative design; confirm in your tenant)</h3>' + table(["Product", "Role in this case", "Label"], PRODUCTS, 560)
          + '<h3>Design Areas</h3>' + table(["ID", "Track", "Design area", "Design choice", "Lead persona", "Requirements"], arch_rows, 820))
s_story = ("<p><b>The Storm That Needed Twelve Qualified People.</b> At 02:10 a storm takes out feeders in three regions. Marcus, the duty manager, needs twelve crew with current switching authority and "
           "four people who can commission a temporary solar-plus-storage unit. The HR system holds 816 competency names, no skills and no certificate dates. He phones depots.</p>"
           "<p>By 05:00 he has a crew, but one person's high-voltage authorisation had lapsed. Nobody knew. Michael Byrne, the union representative, asks how the team was chosen. Dr. Amina Yusuf asks why the system allowed it.</p>"
           "<p>Six months later the same storm returns. The hub holds a governed skills library and a certificate library with expiry dates. Dynamic Teams proposes a shortlist from skills and availability; "
           "the authorisation system confirms status; rest rules block two people who just finished a shift. Marcus approves the roster in twenty minutes.</p>"
           "<h3>Decision Points For Learners</h3><ol><li>What must be true before any skill is loaded?</li><li>Where does authorisation live, and what may the hub show?</li><li>Which parts of a team proposal may a machine decide, and which never?</li></ol>")
s_fit = ("<p>Twelve needs against standard SAP capability. Labels: Documented by SAP, Conditional, Limit noted, Governance gate. Nothing is tenant-tested.</p>"
         + table(["Need", "SAP capability", "Label", "Decision", "Note"], FITGAP, 760)
         + "<h3>Decision Records</h3>" + table(["ID", "Decision", "Statement"], DECISIONS, 520))
s_req = (f'<p>{len(REQS)} requirements across {len(AREAS)} design areas and {len(HUMANS)} personas. Priority: {must} Must ({must*100//len(REQS)}%), {cnt("priority","Should")} Should. All Illustrative.</p>'
         '<p><a class="btn" href="requirements/index.html">Open Filterable Table</a> <a class="btn" href="business-requirements.csv" download>Download CSV</a></p>'
         + table(["Track", "Areas", "Requirements"], [[TRACKS[t], sum(1 for a in AREAS if a[1] == t), sum(1 for r in REQS if r["track"] == t)] for t in "ABCDX"], 420))
s_biz = ("<h3>The Decision</h3><p>Approve a skills-first talent layer for OmniGrid in three waves, starting with the Talent Intelligence Hub and certificates.</p>"
         "<h3>Value Drivers (Illustrative targets, not results)</h3>" + table(["Driver", "Measure", "Direction"], [
             ["Faster staffing of storm and outage teams", "Time to confirm a qualified crew", "Down"],
             ["Fewer lapsed credentials found late", "Certificates expiring unnoticed", "Down"],
             ["Better use of internal talent", "Internal fill rate for opportunities", "Up"],
             ["Targeted reskilling", "Share of renewable-skilled technicians vs demand", "Up"],
             ["Fair access", "Opportunity visibility by group and country", "Even"]], 520)
         + "<h3>Cost Categories</h3><p>Licences, configuration and integration, data load, steward time, training and paid learning time, change and adoption.</p>"
         "<h3>Main Risks</h3><p>See the RAID table in the delivery pack.</p>")
s_case = ('<div class="lab"><h2>Business Case Study</h2><p>The fictional source case this pack builds on: OmniGrid Utilities and its learning and mobility design.</p>'
          '<a class="btn" href="../omnigrid-learning-mobility/index.html">OmniGrid Learning And Mobility Case</a> '
          '<a class="btn" href="../../../../learning-mobility-sectors/index.html">All Sector Case Packs</a></div>')
s_del = (f"<p>{len(REQS)} requirements, {len(STORIES)} stories, {len(TESTS)} test scripts ({len(REQS)} plus 6 cross-cutting), {len(UCS)} AI use cases, {len(PROMPTS)} prompts and {len(SKILLS)} skills. The deck, solution blueprint, talent architecture and certifications are built; see the cards under Online Resources.</p>"
         '<p><a class="btn" href="omnigrid-ti-delivery-workbook.xlsx" download>Workbook (Excel)</a> <a class="btn" href="workbook/index.html">Workbook Viewer</a> <a class="btn" href="delivery/user-stories.csv" download>Stories CSV</a> '
         '<a class="btn" href="delivery/test-scripts.csv" download>Tests CSV</a> <a class="btn" href="delivery/ai-use-cases.csv" download>Use Cases CSV</a></p>'
         "<h3>AI Use Cases</h3>" + table(["ID", "Name", "Autonomy", "Owner", "Never does"], [[u["id"], u["name"], u["autonomy"], u["owner_name"], u["never"]] for u in UCS], 760)
         + "<h3>SAP Activate Plan</h3>" + table(["Phase", "Deliverables", "Quality gate"], ACTIVATE, 560)
         + "<h3>RAID</h3>" + table(["ID", "Type", "Item", "Rating", "Response"], RAID, 700))
s_res = ('<div class="cards">'
         '<div class="card"><span class="k">Excel</span><b>Delivery Workbook</b><small>Personas, requirements, stories, tests, use cases, prompts, fit-gap, plan, RAID, traceability.</small><a class="go" href="omnigrid-ti-delivery-workbook.xlsx" download>Download →</a></div>'
         '<div class="card"><span class="k">Deck</span><b>Case Deck</b><small>60 slides, five topics, five case questions, speaker notes.</small><a class="go" href="deck/index.html">Open →</a></div>'
         '<div class="card"><span class="k">Word</span><b>Solution Blueprint</b><small>Read online or download the .docx.</small><a class="go" href="doc/index.html">Open →</a></div>'
         '<div class="card"><span class="k">Viewer</span><b>Workbook Viewer</b><small>Every sheet, searchable, with CSV download.</small><a class="go" href="workbook/index.html">Open →</a></div>'
         '<div class="card"><span class="k">AI</span><b>AI Prompt Library</b><small>60 prompts for 12 use cases.</small><a class="go" href="ai-codex/index.html">Open →</a></div>'
         '<div class="card"><span class="k">AI</span><b>AI Skill Library</b><small>16 skills in one zip.</small><a class="go" href="ai-skills/index.html">Open →</a></div>'
         '<div class="card"><span class="k">Table</span><b>Requirements Table</b><small>Filter by track, area, persona and priority.</small><a class="go" href="requirements/index.html">Open →</a></div></div>')
lv = re.search(r'<details class="s" id="levels"[\s\S]*?</details>', src).group(0)
lv_top = lv[lv.index("<p><b>BootCamp is not available"):lv.index("<h3>Which Sections")]
MARK = [("Enterprise Context And Personas", "Aware", "Aware", "Practise", "Lead"), ("Application Architecture", "Practise", "Lead", "Lead", "Aware"),
        ("Fit-Gap And Decisions", "Aware", "Practise", "Lead", "Lead"), ("500 Requirements", "Practise", "Lead", "Lead", "Aware"),
        ("Business Case", "Aware", "Aware", "Practise", "Lead"), ("Delivery Pack", "Practise", "Lead", "Practise", "Aware")]
s_levels = lv_top + "<h3>Which Sections Matter At Your Level</h3>" + table(["Case section", "Foundation", "Essentials", "Advanced", "Ultimate"], MARK, 520) + "<p>The marks are a suggested study guide.</p>"
s_next = ("<p>Talent architecture for this case (job families, skills, utility skills taxonomy, certificate library) and the SAP training and certification pointers.</p>"
          '<div class="cards"><div class="card"><span class="k">Scale</span><b>Job Roles</b><small>Jobs, skills, utility skills and career paths.</small><a class="go" href="job-roles/index.html">Job roles →</a></div>'
          '<div class="card"><span class="k">Prove</span><b>Certifications</b><small>SAP training and certification, plus the OmniGrid credential library.</small><a class="go" href="certifications/index.html">Certifications →</a></div></div>')
s_lime = re.search(r'<details class="s" id="lime12"[\s\S]*?</details>', src).group(0)
s_lime_body = s_lime[s_lime.index("</summary>") + 10:-10].replace("SAP SuccessFactors Learning &amp; Opportunity Marketplace", "SAP SuccessFactors Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace")
s_src = (f"<p>Public SAP pages checked on {CASE['checked']}. SAP changes features and releases; confirm in the latest release notes and your own tenant.</p><ul>"
         + "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{E(t)}</a></li>' for t, u in SOURCES) + "</ul>")
SECS = [("context", "Enterprise Context And Personas", s_context, True), ("elim5", "ELIM5 · Explain Like I'm 5: The Tool Shed And The Notice Board", s_elim5, False),
        ("architecture", "Application Architecture", s_arch, False), ("story", "The Story: The Storm That Needed Twelve Qualified People", s_story, False),
        ("fitgap", "Fit-Gap And Decisions", s_fit, False), ("requirements", "500 Requirements", s_req, False), ("business", "Business Case", s_biz, False),
        ("casestudy", "Business Case Study", s_case, False), ("delivery", "Delivery Pack", s_del, False), ("resources", "Online Resources", s_res, False),
        ("lime12", "LIME 12 Mapping", s_lime_body, False), ("levels", "BootCamp Levels: Foundation To Ultimate", s_levels, False),
        ("next", "Job Roles And Certifications", s_next, False), ("sources", "Sources", s_src, False)]
SUBS = {"context": "The fictional enterprise, its starting point and its people.", "elim5": "The whole case as a short story with an analogy.",
        "architecture": "25 design areas in four tracks and who leads each.", "story": "A storm, a lapsed credential and a better answer.",
        "fitgap": "12 needs against standard SAP, 8 decision records.", "requirements": "500 requirements across every design area.",
        "business": "The decision, value drivers, cost and risk.", "casestudy": "The source case this pack builds on.",
        "delivery": "Stories, tests, AI use cases, Activate plan, RAID.", "resources": "Excel, AI libraries and the requirements table.",
        "lime12": "Utilities sector, HR domain, application stream.", "levels": "Foundation to Ultimate.", "next": "Talent architecture and certifications.", "sources": "Public SAP pages this was checked against."}
cards = "".join(f'<a class="card" href="#{sid}"><span class="k"><span class="sla-cn">{num(i)}.</span> {E(t.split(":")[0].split(" ·")[0])}</span><b>{E(t)}</b><small>{E(SUBS[sid])}</small><span class="go">Explore →</span></a>' for i, (sid, t, b, o) in enumerate(SECS, 1))
ctas = "".join(f'<a class="btn" href="#{sid}"><span class="sla-cn">{num(i)}.</span> {E(t.split(":")[0].split(" ·")[0])}</a>' for i, (sid, t, b, o) in enumerate(SECS, 1))
tags = "".join(f"<span>{E(x)}</span>" for x in ["38,000 employees (fictional)", "17 countries", f"{len(AREAS)} design areas", f"{len(REQS)} requirements", "16 personas plus 4 AI-driven", "SAP SuccessFactors Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace"])
import ti_shared as TS
nav = TS.nav_html(0, "index.html")
head = src[:src.index("<main>")].replace("<title>OmniGrid Utilities Ltd. | SuccessLabs Academy</title>", f"<title>{E(CASE['title'])} | SuccessLabs Academy</title>")
tail = src[src.rindex("</main>"):]
sap_aside = (f'<aside class="sap"><b>SAP dates.</b> As checked on {CASE["checked"]}: SAP changes features, release dates and names. Confirm the latest SAP release notes and your own tenant before you design. '
             + " · ".join(f'<a href="{u}" rel="noopener" target="_blank">{E(t)}</a>' for t, u in SOURCES[:3]) + "</aside>")
main = (f'<main><h1>{E(CASE["company"])}</h1><p class="sub">{E(CASE["sub"])}</p>{nav}{sap_aside}'
        '<p style="color:#fff">How a fictional utility builds one skills language, personal growth portfolios, dynamic teams for storms and projects, and a fair opportunity marketplace.</p>'
        f'<div class="ctas">{ctas}</div><div class="tags">{tags}</div><div class="cards">{cards}</div>'
        '<p><button class="btn" type="button" onclick="document.querySelectorAll(\'details\').forEach(function(d){d.open=true})">Expand all sections</button></p>'
        + "".join(sec(i, sid, t, b, o) for i, (sid, t, b, o) in enumerate(SECS, 1)))
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(head + main + tail)

# ---------- sub-pages (shell reused) ----------
def subpage(path, title, h1, body):
    nav2 = '<nav aria-label="Case pages"><a href="../index.html">Case pack</a><a href="../../../../../learning-mobility-sectors/index.html">All sectors</a></nav>'
    h = head.replace(f"<title>{E(CASE['title'])} | SuccessLabs Academy</title>", f"<title>{E(title)} | SuccessLabs Academy</title>")
    h = h.replace('href="../../../../../index.html"', 'href="../../../../../../index.html"').replace('href="../../../../learning-mobility-sectors/index.html"', 'href="../../../../../learning-mobility-sectors/index.html"')
    open(path, "w", encoding="utf-8").write(h + f'<main><h1>{E(h1)}</h1>{nav2}{body}' + tail)
fil = lambda col, vals: f'<label>{col}<select data-col="{col}"><option value="">All</option>' + "".join(f"<option>{E(v)}</option>" for v in vals) + "</select></label>"
rrows = "".join(f'<tr data-Track="{E(r["track_name"])}" data-Area="{r["area"]}" data-Persona="{E(r["pname"])}" data-Priority="{r["priority"]}"><td>{r["id"]}</td><td>{E(r["track_name"])}</td><td>{r["area"]} {E(r["area_name"])}</td><td>{E(r["stage"])}</td><td>{E(r["pname"])}</td><td>{E(r["text"])}</td><td>{r["priority"]}</td><td>{r["verify"]}</td></tr>' for r in REQS)
rbody = ('<section><div class="rf">' + fil("Track", [TRACKS[t] for t in "ABCDX"]) + fil("Area", [a[0] for a in AREAS]) + fil("Persona", [p[1] for p in HUMANS]) + fil("Priority", ["Must", "Should"]) +
         '</div><p id="rc"></p><p><a class="btn" href="../business-requirements.csv" download>Download CSV</a></p><div class="x"><table style="min-width:900px"><thead><tr><th>ID</th><th>Track</th><th>Design area</th><th>Stage</th><th>Persona</th><th>Requirement</th><th>Priority</th><th>Verify</th></tr></thead><tbody id="rb">' + rrows +
         '</tbody></table></div></section><script>(function(){var s=document.querySelectorAll(".rf select"),r=document.querySelectorAll("#rb tr");function f(){var n=0;r.forEach(function(x){var ok=true;s.forEach(function(e){var v=e.value;if(v&&x.getAttribute("data-"+e.getAttribute("data-col"))!==v)ok=false});x.style.display=ok?"":"none";if(ok)n++});document.getElementById("rc").textContent=n+" of "+r.length+" requirements shown"}s.forEach(function(e){e.addEventListener("change",f)});f()})()</script>')
subpage(os.path.join(OUT, "requirements", "index.html"), "500 Requirements", "500 Requirements", rbody)
pbody = ('<section><p>60 prompts for 12 use cases. Fictional and illustrative. Do not paste real personal data.</p><p><a class="btn" href="omnigrid-ti-ai-prompt-library.csv" download>CSV</a> <a class="btn" href="omnigrid-ti-ai-prompt-library.md" download>Markdown</a></p>'
         + table(["ID", "Type", "Title", "Prompt"], [[p["id"], p["type"], p["title"], p["text"]] for p in PROMPTS], 800) + "</section>")
subpage(os.path.join(OUT, "ai-codex", "index.html"), "AI Prompt Library", "AI Prompt Library", pbody)
kbody = ('<section><p>16 skills: 12 for the use cases and 4 utility skills. <a class="btn" href="omnigrid-ti-ai-skill-library.zip" download>Download Zip</a></p>'
         + table(["Skill", "Use when"], [[n, d] for n, d, _ in SKILLS], 640) + "</section>")
subpage(os.path.join(OUT, "ai-skills", "index.html"), "AI Skill Library", "AI Skill Library", kbody)

# ---------- hub: add to Bonus Case Study ----------
hub = open(HUB, encoding="utf-8").read()
marker = "<!-- ogt-bonus -->"
entry = (marker + f'<p><b>Talent Intelligence: Skills, Growth Portfolio, Dynamic Teams and Opportunity Marketplace.</b> OmniGrid Utilities Ltd. (fictional). A storm needs twelve qualified people at 02:10 and nobody can see who is current.</p>'
         f'<p><a class="go" href="../10-HR06-UT-utilities/05-Ultimate/bootcamp/{CASE["slug"]}/index.html">Case pack →</a></p><!-- /ogt-bonus -->')
if marker in hub:
    hub = re.sub(r"<!-- ogt-bonus -->[\s\S]*?<!-- /ogt-bonus -->", entry, hub)
else:
    hub = hub.replace("</details></main>", entry + "</details></main>", 1)
open(HUB, "w", encoding="utf-8").write(hub)

# ---------- master spec ----------
os.makedirs(os.path.join(ROOT, "_source-of-truth"), exist_ok=True)
spec = dict(series="HR06-OGT", case=CASE, products=[p[0] for p in PRODUCTS], tracks=TRACKS, areas=[dict(id=a[0], track=a[1], name=a[2]) for a in AREAS],
            counts=dict(personas=len(HUMANS), agents=len(AGENTS), requirements=len(REQS), stories=len(STORIES), tests=len(TESTS), use_cases=len(UCS), prompts=len(PROMPTS), skills=len(SKILLS)),
            id_patterns=dict(requirement="OGT-TI-NNN", story="US-OGT-TI-NNN", test="TC-OGT-NNN", use_case="AIU-OGT-NN", prompt="PR-OGT-NNN"),
            priority=dict(Must=must, Should=cnt("priority", "Should")), label="Illustrative", pilot_sector="Utilities")
json.dump(spec, open(os.path.join(ROOT, "_source-of-truth", "hr06-ti-master-spec.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps(spec["counts"]), spec["priority"])
