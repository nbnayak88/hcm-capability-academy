# -*- coding: utf-8 -*-
"""Talent architecture workbook and Job Roles page for the OmniGrid Talent Intelligence case."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from ti_shared import *
from talent_ti import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# ---------- tables ----------
JOBS, SKILLS = [], []
fam_skill_ids = {}
for fi, (fam, purpose, titles, skills, nxt) in enumerate(FAMILIES, 1):
    ids = []
    for si, s in enumerate(skills, 1):
        sid = f"SKL-{fi}{si:02d}"; SKILLS.append((sid, fam, s)); ids.append((sid, s))
    fam_skill_ids[fam] = ids
    for gi, (title, (grade, lvl, prim, sec_)) in enumerate(zip(titles, GRADES), 1):
        prof = "; ".join(f"{s} ({prim if k < 4 else sec_})" for k, (_, s) in enumerate(ids))
        JOBS.append((f"JOB-TI-{fi}{gi:02d}", fam, title, grade, lvl, prof))
assert len(JOBS) == 32 and len(SKILLS) == 64
PATHS = [(f[0], " → ".join(f[2]), f[4]) for f in FAMILIES]
PMAP = [(f"OGU-HR06-{p[0]}", p[1], p[2], PERSONA_MAP[p[0]][0], PERSONA_MAP[p[0]][1]) for p in HUMANS]
fam_names = {f[0] for f in FAMILIES}
assert all(v[0] in fam_names for v in PERSONA_MAP.values())
UFAM_ROWS = []
USK = []
for n, (uf, skill, typ, crit, ev) in enumerate(USKILLS, 1):
    USK.append((f"SK-OGT-{n:03d}", uf, skill, typ, crit, ev))
UFN = {u[0]: u[1] for u in UFAM}
skill_names = {s[2] for s in USK}
assert all(c[2] in skill_names for c in CERTS), [c[2] for c in CERTS if c[2] not in skill_names]
CERT_ROWS = [(f"CL-OGT-{i:02d}", c[0], c[1], c[2], c[3], "Interval and issuing body set by the regulator or OmniGrid policy; confirm per country") for i, c in enumerate(CERTS, 1)]
crit_by_uf = {}
for r in USK:
    if r[4] == "Yes": crit_by_uf[r[1]] = crit_by_uf.get(r[1], 0) + 1
UFAM_ROWS = [(u[0], u[1], u[2], sum(1 for r in USK if r[1] == u[0]), crit_by_uf.get(u[0], 0)) for u in UFAM]

# ---------- workbook ----------
F = "Arial"
HF = Font(name=F, bold=True, color="FFFFFF", size=10); HFILL = PatternFill("solid", fgColor="2E5A12"); BODY = Font(name=F, size=10)
wb = Workbook(); ws0 = wb.active; ws0.title = "README"

def sheet(title, header, data, widths):
    ws = wb.create_sheet(title)
    ws.append(header)
    for c in ws[1]:
        c.font = HF; c.fill = HFILL; c.alignment = Alignment(vertical="center", wrap_text=True)
    for r in data: ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = BODY; c.alignment = Alignment(vertical="top", wrap_text=True)
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    return ws

sheet("Job Families", ["Family", "Purpose"], [(f[0], f[1]) for f in FAMILIES], [40, 80])
sheet("Jobs", ["Job ID", "Family", "Job title", "Grade", "BootCamp level", "Skills (proficiency 1-5)"], JOBS, [12, 38, 40, 18, 16, 110])
sheet("Skills", ["Skill ID", "Family", "Skill"], SKILLS, [12, 40, 44])
sheet("Proficiency Scale", ["Level", "Name", "Meaning"], PROFICIENCY, [8, 18, 70])
sheet("Competencies", ["Competency", "What it looks like"], COMPETENCIES, [30, 90])
sheet("Career Paths", ["Family", "Path", "Common next move"], PATHS, [38, 110, 36])
sheet("Persona Mapping", ["Persona ID", "Name", "Role", "Closest job family", "Mapping basis"], PMAP, [16, 20, 48, 40, 60])
sheet("Utility Families", ["Family ID", "Utility skill family", "Covers", "Skills", "Safety or regulation critical skills"], UFAM_ROWS, [10, 38, 52, 10, 20])
sheet("Utility Skills", ["Skill ID", "Family ID", "Skill", "Type", "Safety or regulation critical", "Assessment evidence"], USK, [12, 10, 44, 24, 18, 60])
sheet("Certificate Library", ["Certificate ID", "Certificate or licence", "Applies to", "Linked skill", "What the hub shows", "Expiry rule"], CERT_ROWS, [14, 38, 44, 36, 60, 60])

# live count formulas on README (counts are derived, never typed)
README = [("OmniGrid Utilities Talent Intelligence · talent architecture", None),
          ("OmniGrid Utilities Ltd., its people, structures, volumes, incidents and results are fictional and illustrative. Nothing here is tenant-tested. This workbook proposes a starting taxonomy for validation workshops. It is not a job offer, a pay grade or work authorisation, and it is not legal or professional advice.", None),
          (f"As checked on {CASE['checked']}: SAP changes features, release dates and names. Confirm the latest SAP release notes and your own tenant before you design.", None),
          ("Part A (Job Families to Persona Mapping) follows the reference OmniGrid workbook: consultant practice roles for this BootCamp. Part B (Utility Families, Utility Skills, Certificate Library) is the proposed content OmniGrid would load into the Talent Intelligence Hub.", None),
          ("Sheet", "Rows")]
for i, (a, b) in enumerate(README, 1):
    ws0.cell(row=i, column=1, value=a).font = Font(name=F, bold=(i in (1, 5)), size=12 if i == 1 else 10)
    ws0.cell(row=i, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    if b: ws0.cell(row=i, column=2, value=b).font = Font(name=F, bold=True, size=10)
r0 = len(README) + 1
for k, name in enumerate(wb.sheetnames[1:], r0):
    ws0.cell(row=k, column=1, value=name).font = BODY
    ws0.cell(row=k, column=2, value=f"=COUNTA('{name}'!A:A)-1").font = BODY
ws0.column_dimensions["A"].width = 110; ws0.column_dimensions["B"].width = 10
wbp = os.path.join(OUT, "job-roles"); os.makedirs(wbp, exist_ok=True)
XLSX = os.path.join(wbp, "omnigrid-ti-talent-architecture.xlsx")
wb.save(XLSX)

# ---------- Job Roles page ----------
by_fam = {}
for j in JOBS: by_fam.setdefault(j[1], []).append(j)
fam_html = ""
for f in FAMILIES:
    rows = [[j[2], j[3], j[4], j[5]] for j in by_fam[f[0]]]
    fam_html += f"<h3>{E(f[0])}</h3><p class='note'>{E(f[1])}</p>" + table(["Job", "Grade", "BootCamp level", "Skills (proficiency 1-5)"], rows, 640)
body = ('<section><p>Plan your career deliberately in the <b>School of Career Acceleration Lab for Excellence</b> (intent: SCALE): resume writing, interview readiness, LinkedIn presence and career planning.</p>'
        '<p><a href="https://scale.successlabsacademy.com/" class="btn" rel="noopener" target="_blank">Open the SCALE Lab</a> '
        '<a class="btn" href="omnigrid-ti-talent-architecture.xlsx" download>Download .xlsx</a></p>'
        '<p class="note">A proposed starting taxonomy for validation. Not a job offer or a pay grade. Part A is for people who build and run this solution. Part B is the utility skills content OmniGrid would load into the hub.</p></section>'
        '<details class="s" id="jobs" open><summary>Part A · Job Families, Jobs And Skills</summary>' + fam_html + '</details>'
        '<details class="s" id="skills"><summary>Part A · Skills</summary>' + table(["Skill ID", "Family", "Skill"], SKILLS, 520) + '</details>'
        '<details class="s" id="scale"><summary>Part A · Proficiency Scale And Competencies</summary>' + table(["Level", "Name", "Meaning"], PROFICIENCY, 480)
        + "<h3>Competencies</h3>" + table(["Competency", "What it looks like"], COMPETENCIES, 520) + '</details>'
        '<details class="s" id="paths"><summary>Part A · Career Paths And Persona Mapping</summary>' + table(["Family", "Path", "Common next move"], PATHS, 640)
        + "<h3>Persona Mapping</h3><p class='note'>Business personas keep their business role; the mapped family is the practice area closest to their input, not a job offer.</p>"
        + table(["Persona ID", "Name", "Role", "Closest job family", "Mapping basis"], PMAP, 760) + '</details>'
        '<details class="s" id="utility"><summary>Part B · Utility Skills Taxonomy For The Hub</summary>'
        '<p>A proposed starting library for validation with data stewards. Safety or regulation critical is marked Yes only where a safety or regulatory basis exists; the evidence names a gate, never a person.</p>'
        + table(["Family ID", "Utility skill family", "Covers", "Skills", "Safety or regulation critical skills"], UFAM_ROWS, 640)
        + "<h3>Skills</h3>" + table(["Skill ID", "Family", "Skill", "Type", "Safety or regulation critical", "Assessment evidence"], [(r[0], UFN[r[1]], r[2], r[3], r[4], r[5]) for r in USK], 820) + '</details>'
        '<details class="s" id="certs"><summary>Part B · Certificate Library</summary>'
        '<p>Regulated credentials with expiry. Switching and high-voltage authorisation status is read from the authorisation system of record; the hub never grants it (decision D3).</p>'
        + table(["ID", "Certificate or licence", "Applies to", "Linked skill", "What the hub shows", "Expiry rule"], CERT_ROWS, 900) + '</details>')
subpage("job-roles", "Job Roles · Powered By SCALE", "Job Roles · Powered By SCALE",
        f"Talent architecture: {len(JOBS)} jobs in {len(FAMILIES)} families, {len(SKILLS)} skills, {len(COMPETENCIES)} competencies, plus {len(USK)} utility skills and {len(CERT_ROWS)} certificates", body, "job-roles/index.html")

COUNTS = dict(families=len(FAMILIES), jobs=len(JOBS), skills=len(SKILLS), competencies=len(COMPETENCIES), utility_skills=len(USK), certificates=len(CERT_ROWS), utility_families=len(UFAM_ROWS))
if __name__ == "__main__":
    print(COUNTS)
