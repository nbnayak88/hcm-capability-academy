# -*- coding: utf-8 -*-
"""Slide content for the OmniGrid Talent Intelligence topic deck (sla-ppt rules).
Titles are written in sentence case here; the JS builder forces Title Case. All company data is synthetic."""
from content_ti import USECASES, FITGAP, CASE
from talent_ti import UFAM, USKILLS

T1, T2, T3, T4, T5 = ("Talent Intelligence Hub", "Growth Portfolio", "Dynamic Teams", "Opportunity Marketplace", "Platform, Privacy And Value")
FOOT = "BootCamp | HR06 | Architecting Continuous Learning & Mobility | SAP SuccessFactors Learning and Opportunity Marketplace"

# utility families with counts, derived from the talent module so the deck and workbook agree
fam_rows = []
for fid, name, covers in UFAM:
    sk = [s for s in USKILLS if s[0] == fid]
    fam_rows.append([name, sk[0][1], str(len(sk)), str(sum(1 for s in sk if s[3] == "Yes"))])

aut = {}
for u in USECASES:
    aut.setdefault(u[2].split()[0], []).append(u)
def uc_card(code, label):
    us = aut.get(code, [])
    ex = us[0]
    return [f"{label}: {len(us)} Use Cases", f"Example: {ex[1]}. {ex[5]} Never: {ex[6].rstrip('.')}."]

S = []
def add(**k): S.append(k)

add(k="cover", title="Talent Intelligence For A Utility", sub="Skills, Growth Portfolio, Dynamic Teams And Opportunity Marketplace At OmniGrid Utilities Ltd. (Fictional)", line="Topic Deck · Utilities · HR06",
    notes="Welcome. This deck follows one storm night at a fictional utility and shows how four SAP products work together on one skills language. All company data is synthetic. Product claims are labelled Documented by SAP, Conditional, Limit noted or Governance gate, and nothing is tenant-tested.")
add(k="cards", chip="Agenda", title="Agenda And Outcomes", cards=[
    [T1, "One skills language. 816 old competencies handled by decision, not copied."],
    [T2, "Owned by the employee and reachable by staff without a desk."],
    [T3, "Qualified teams in minutes. Safety and rest rules come first."],
    [T4, "Fair matches with a reason, never a promise of a job."],
    ["Platform, Privacy And Value", "Permissions, AI review, integration, fit-gap and measures."]], cols=3,
    callout="Five topics, five scenario questions, one storm night.",
    notes="Walk through the five topics. After each topic there is one case question with an answer slide. Ask learners to note which product they would switch on first and why.")
add(k="stats", chip="Context", title="The Company: OmniGrid Utilities", stats=[["38,000", "Employees (fictional)"], ["17", "Countries"], ["816", "Competencies in the library"], ["0", "Skills and certificates loaded"]],
    callout="OmniGrid runs generation, networks, retail energy and water services. Field authorisations are specific to network, voltage, asset and region.",
    notes="OmniGrid is fictional. The starting point is a library full of competency names with no skills and no certificate dates. That gap is what the storm exposes.")
add(k="split", chip="Scenario", title="The Storm", left=["At 02:10 a storm takes out feeders in three regions.", "Marcus, the duty manager, needs twelve crew with current switching authority and four people who can commission a temporary solar-plus-storage unit.", "The HR system holds 816 competency names, no skills and no certificate dates. He phones depots."],
    right_title="What Marcus Needs", right=["Twelve people with current switching authority", "Four people who can commission storage", "Nobody over their rest limit", "A reason he can explain afterwards"],
    notes="Read the storm aloud. Ask: how long would your own organisation take to find twelve qualified people at 02:10? Keep the answer for the replay in Topic 3.")
add(k="cards", chip="Scenario", title="What Went Wrong", cards=[
    ["Eight Labels For One Skill", "Hundreds of authors wrote the competency library. One hammer has eight names."],
    ["No Certificate Dates", "One high-voltage authorisation had lapsed. Nobody knew until after the roster was set."],
    ["No Reason Given", "The union representative asked how the team was chosen. Nobody could say."]], cols=3,
    callout="Dr. Amina Yusuf asks why the system allowed it. Michael Byrne asks how the team was chosen.",
    notes="Three failures, three themes: a shared language, current credentials, and explainable choices. The rest of the deck answers each one.")
add(k="flow", chip="Overview", title="How The Four Products Fit Together", steps=[
    [T1, "One governed library of skills and certificates"], [T2, "What each employee can do and wants to learn"], [T3, "Qualified teams beyond the hierarchy"], [T4, "Matches to learning, mentors, assignments and teams"]],
    callout="The hub is the foundation. The other three read from it.",
    notes="Product roles in one line each. Stress that the hub is the base layer. If the library is noisy, every other product repeats the noise.")
add(k="split", chip="ELIM5", title="ELIM5: The Tool Shed And The Notice Board", left=["Imagine a big tool shed. Every tool has a label, but hundreds of people wrote the labels, so one hammer has eight names.", "The hub gives every tool one clear label.", "Each child keeps a little box of what they can do and want to learn. The child owns the box.", "A team captain reads the labels and boxes and picks a team. A notice board shows each child the games they might enjoy."],
    right_title="Who Is Who", right=["Tool labels: the skills library", "The child's box: the growth portfolio", "The team captain: dynamic teams", "The notice board: the opportunity marketplace"],
    notes="Use this with anyone new to the topic, including executives. Ask a learner to retell it with their own analogy.")

# ---------------- Topic 1 ----------------
add(k="divider", chip="Topic 1", title=T1, learn=["Build one governed skills and certificate library", "Decide what happens to the 816 existing competencies", "Set ownership, scales and a change process"],
    notes="Topic 1 builds the foundation. Everything in Topics 2 to 4 reads from it.")
add(k="cards", chip=T1, title="Skills Library And Attributes Library", cards=[
    ["Skills Library", "What people can do, in OmniGrid words, grouped in families for electricity and water."],
    ["Attributes Library", "The hub holds skills and other attributes such as competencies and certificates. Documented by SAP."],
    ["Skills Ontology", "Links between related skills. Conditional: confirm the taxonomy and release in your tenant."],
    ["Why It Matters", "Teams, recommendations and job profiles all read the same label."]], cols=2,
    callout="Documented by SAP: library and ontology. Conditional: alignment to an outside taxonomy.",
    notes="Define the three terms. Be clear which parts are standard and which need tenant confirmation. Do not promise an outside taxonomy match before checking the tenant.")
add(k="table", chip=T1, title="Utility Skill Families", head=["Family", "Example skills", "Skills", "Safety critical"], rows=fam_rows, widths=[3.0, 3.8, 0.9, 1.2],
    notes="Show the eight families. The safety critical column is where the hub must be strictest. Counts are read from the talent architecture workbook.")
add(k="table", chip=T1, title="The 816 Competencies: Decide, Do Not Copy", head=["Decision", "Meaning", "OmniGrid example"], rows=[
    ["Retain", "Keep as a behavioural competency", "Safety leadership"],
    ["Convert", "Turn into a skill with levels", "Underground cable jointing"],
    ["Merge", "Combine duplicate names into one item", "Eight labels for confined-space entry become one"],
    ["Retire", "Remove with an effective date", "A superseded scheme name"]], widths=[1.6, 3.6, 3.6],
    callout="Decision D1: skills before competencies. Never copy all 816 items as skills.",
    notes="Each of the 816 items gets a recorded decision. Conversion is a steward decision, never automatic. Mention that competency ratings already given need a cut-over rule.")
add(k="cards", chip=T1, title="Attribute Types, Tags And Behaviours", cards=[
    ["Attribute Types", "Technical skills, regulated qualifications and softer attributes are kept apart."],
    ["Tags", "Classify items by job family, site and asset class so search works."],
    ["Behaviours", "What a person does at each level, in plain words."],
    ["Safety Behaviours", "Stop-work and permit adherence are written as observable behaviours."]], cols=2,
    notes="Types, tags and behaviours are small design choices that decide whether search and recommendations are useful later. Plain language matters in 17 countries.")
add(k="cards", chip=T1, title="Proficiency, Rating Scales And History", cards=[
    ["One Shared Scale", "Same level meanings in every depot and country."],
    ["Who May Rate", "Self, manager, assessor or peer, by rule."],
    ["Evidence First", "A safety-critical rating needs evidence before it counts."],
    ["History Kept", "Past ratings stay for audit and trend."]], cols=2,
    callout="A rating is not an authorisation. Decision D3 keeps authorisation outside the hub.",
    notes="Calibration across depots is a real task. Ask: who is allowed to rate a switching skill, and what evidence do they need?")
add(k="table", chip=T1, title="Certificate Library For Regulated Credentials", head=["Certificate", "What the hub shows", "Source of truth"], rows=[
    ["Switching and operating authorisation", "Status only", "Authorisation system"],
    ["High-voltage authorised person", "Status only", "Authorisation system"],
    ["Confined-space entry", "Issue date, expiry, issuing body, alerts", "Issuing body, checked at source"],
    ["Working at height and rescue", "Issue date, expiry, issuing body, alerts", "Issuing body, checked at source"],
    ["Water treatment operator licence", "Licence reference, expiry, issuing body", "Regulator, per country"]], widths=[3.3, 3.2, 2.3],
    callout="Conditional: confirm certificate fields and expiry alerts in your tenant. The certificate library starts empty.",
    notes="Two kinds of certificate. For authorisation the hub only displays status. For ordinary certificates the hub holds dates and alerts. Intervals are set by the regulator or OmniGrid policy, never typed in by us.")
add(k="table", chip=T1, title="Stewards And The Change Process", head=["Item", "Owner", "Change route"], rows=[
    ["Skills library", "Skills steward", "Change request with effective date"],
    ["Certificate library", "Authorisation and safety office", "Change request and source check"],
    ["Ratings", "Assessors and managers", "Evidence recorded, history kept"],
    ["Data quality", "Learning records and data owner", "Weekly report and correction route"],
    ["Attribute types and tags", "Talent architecture lead", "Design review"]], widths=[2.6, 3.0, 3.2],
    callout="Decision D2: every library item, tag and attribute type has a named business owner.",
    notes="No owner, no item. Ask learners who would own a skill that spans electricity and water.")
add(k="quiz", chip="Case Question 1", title="Competency Copy Request", q="The steward finds eight competency names for confined-space entry among the 816. A project manager wants all 816 copied into the skills library by Friday to show progress. What should the steward do?",
    opts=["Copy all 816 now and merge duplicates later", "Load only the 40 most used competencies and ignore the rest", "Record a decision for each item (retain, merge, convert or retire), then load the converted skills", "Ask each depot to rename its competencies and reload when finished"], ans=2,
    notes="Give learners a minute. Most will pick A because of the Friday pressure. The answer is on the next slide.")
add(k="answer", chip="Answer 1", title="Answer: Decide First, Then Load", letter="C",
    why="Each item gets a recorded decision (D1), so the library starts clean and every item has an owner.",
    fails=["A copies the noise into the library and makes the later clean-up a risk (R1).", "B leaves most items with no decision, no owner and an unknown fate.", "D hands naming back to hundreds of authors and skips the steward decision."],
    remember="Decide first, then load.", notes="Link the answer to risk R1. Pressure to show progress is common. The better progress measure is the share of items with a decision.")

# ---------------- Topic 2 ----------------
add(k="divider", chip="Topic 2", title=T2, learn=["Decide what belongs in a portfolio and who owns it", "Reach staff who have no desk or device", "See how learning and work experience flow in"],
    notes="The portfolio is the employee's. That sentence drives every design choice in this topic.")
add(k="cards", chip=T2, title="What Belongs In The Portfolio", cards=[
    ["Skills", "Added or confirmed by the employee."], ["Strengths And Work Styles", "How the person works best."],
    ["Interests And Aspirations", "Where the person wants to grow."], ["Experience And Evidence", "Assignments, sign-offs and storm work."]], cols=2,
    callout="Design choice (Illustrative): content that is not needed for growth, such as health or union membership, stays out.",
    notes="SAP describes the growth portfolio as a repository for role-specific and person-specific attributes. OmniGrid decides the launch scope by population and country.")
add(k="split", chip=T2, title="The Employee Owns It", left=["The employee sees the whole portfolio.", "The employee sees who can see what.", "Notice and consent come before sharing."],
    right_title="Others See Agreed Views", right=["Manager: team skills and gaps", "Talent partner: succession views for critical roles", "Union representative: agreed aggregates only"],
    notes="Managers do not see everything about a person. Michael Byrne, the union representative, sees agreed aggregates, not individual portfolios.")
add(k="flow", chip=T2, title="Experience From Storm Work", steps=[["Assignment", "A storm or outage task"], ["Sign-off", "Task signed off on the job"], ["Recorded", "Experience proposed to the portfolio"], ["Confirmed", "Employee accepts or edits"], ["Portfolio Updated", "Experience and evidence kept"]],
    callout="Evidence is kept only as long as the retention rule allows, and removed on request.",
    notes="Work experience becomes visible only after the employee confirms. That keeps the portfolio theirs.")
add(k="cards", chip=T2, title="Recommendations That Give A Reason", cards=[
    ["Learning", "From the gap between profile and target role."], ["Mentors", "People who hold the skill you want."],
    ["Stretch Assignments", "Short tasks that build a skill on the job."], ["Reskilling Paths", "From declining roles to renewable and grid-digital roles."]], cols=2,
    callout="Every recommendation shows its reason and never replaces a manager's judgement.",
    notes="Marketplace recommendations rely on portfolio data. Ask: would you trust a recommendation with no reason?")
add(k="table", chip=T2, title="Reaching Staff Without A Desk", head=["Barrier", "Design choice"], rows=[
    ["No company device", "Shared kiosks at depots and plants"], ["No time", "Paid time for the portfolio and learning"],
    ["Language and reading level", "Plain words in the languages of the 17 countries"], ["Disability", "Support for assistive technology and a screen reader"]], widths=[3.2, 5.6],
    callout="Design area AR13. Mobile, kiosk and screen reader tests are cross-cutting test cases.",
    notes="Frontline access decides whether the whole case works. A portfolio nobody can open does not help a storm crew.")
add(k="flow", chip=T2, title="Learning Completion Updates The Portfolio", steps=[["Course Done", "Learner completes a Learning item"], ["Rating Linked", "Item is linked to a skill or competency rating"], ["Portfolio Updated", "SAP Community: updates only if higher than the current rating"], ["Refresh", "Marketplace uses the new data"], ["Certificate Check", "Design check: expiry is tracked separately"]],
    callout="Documented by SAP: steps 1 to 4. Design check: a higher rating never replaces a certificate expiry check.",
    notes="The linkage is documented by SAP in the Learning and hub integration notes. Our design check is about safety: a skill rating and a certificate are different things.")
add(k="quiz", chip="Case Question 2", title="Rating Versus Certificate", q="Stefan, an electricity technician, wants to move to water operations. His portfolio shows confined-space entry as Proficient from a course two years ago, but his certificate expired last month. Lars needs a rota. What should the design do?",
    opts=["Keep the skill in his portfolio and show the expired certificate, so he is left off confined-space work until it is renewed", "Remove the skill from the portfolio because the certificate expired", "Let the manager override the expiry for this week", "Use the course rating, because it is higher than the certificate"], ans=0,
    notes="Pause on the word override. Ask who has the right to waive an expiry. The answer is no one in the hub.")
add(k="answer", chip="Answer 2", title="Answer: Skill Stays, Expiry Shows", letter="A",
    why="The skill is real and belongs to Stefan. The certificate expiry is a separate fact the rota must respect.",
    fails=["B erases a real skill and discourages honest records.", "C lets a person waive a safety control the hub does not own (D3).", "D treats a rating as an authorisation, which it is not."],
    remember="A rating is not a licence.", notes="Connect to Stefan's fair test of the difference between electricity and water work. His portfolio proves skill, not authority.")

# ---------------- Topic 3 ----------------
add(k="divider", chip="Topic 3", title=T3, learn=["Start every team from a business demand", "Propose people by skills, certificates and availability", "Keep authorisation and rest rules outside the machine's decision"],
    notes="Dynamic teams exist beyond the formal hierarchy. They are fast, so the rules must be clear before the storm.")
add(k="flow", chip=T3, title="Demand Before Members", steps=[["Business Demand", "Storm, restoration, commissioning or water-quality project"], ["Purpose And Measure", "Duration and success measure"], ["Roles And Skills", "What the team needs"], ["Sponsor And Budget", "Named owners"], ["Team Opens", "Members invited by the leader"]],
    callout="A dynamic team is not a reporting line.",
    notes="Never start from names. Start from the demand, the roles and the skills. Names come last.")
add(k="table", chip=T3, title="Skill-Based Team Proposal", head=["Input", "Used for", "Type of rule"], rows=[
    ["Skills and level", "Fit to a role", "Rank"], ["Certificates", "Current and not expired", "Hard filter"], ["Availability", "From rotas and leave", "Hard filter"],
    ["Home-role release", "Manager agrees", "Hard filter"], ["Location", "Travel time", "Rank"]], widths=[2.6, 3.6, 2.6],
    callout="A team leader reviews the shortlist and decides. The proposal never invites anyone.",
    notes="Hard filters remove people. Ranks only order them. This split is a design choice (Illustrative) and should be agreed in Explore.")
add(k="split", chip=T3, title="Availability, Rotas And Rest Rules", left=["Availability is taken from rotas and leave.", "A person gives an agreed share of working time to a team.", "The home-role release is agreed with the line manager."],
    right_title="Always Wins", right=["Maximum hours and rest rules for call-out work", "A conflict rule when two teams ask for the same person", "No proposal overrides a rest limit"],
    notes="Decision D6: rest rules win. Hours and rotas live in the scheduling system. The hub reads them through an integration (Conditional).")
add(k="layers", chip=T3, title="Authorisation Stays Outside The Hub", layers=[
    ["Decision", ["Duty manager approves the roster"]], ["Dynamic Teams", ["Team proposal and shortlist"]], ["Talent Intelligence Hub", ["Skills", "Certificates", "Status (read only)"]], ["Authorisation System", ["Grants and revokes switching authority"]]],
    callout="Governance gate: the hub checks status. It never grants authorisation.",
    notes="Draw the arrows from the bottom layer up. Status flows up. Nothing flows down from the hub to the authorisation system.")
add(k="cards", chip=T3, title="Team Objectives And OKRs", cards=[
    ["Objectives", "Linked to business goals."], ["Progress", "Updated by team members."], ["Contribution", "A view for each member."], ["No Double Counting", "Team work and performance conversations stay separate."]], cols=2,
    callout="Conditional: team OKRs need SAP SuccessFactors Performance and Goals. Confirm licensing.",
    notes="SAP documents OKRs for dynamic teams with Performance and Goals. Check the licence before design area AR18.")
add(k="flow", chip=T3, title="Closing A Team And Writing Back", steps=[["Closure Criteria", "Purpose met or demand ended"], ["Release", "People return to home roles"], ["Write Back", "Experience goes to each portfolio"], ["Lessons", "Captured for the next team"], ["Recognition", "Within OmniGrid guardrails"]],
    notes="Teams end cleanly. The portfolio gains experience only after the person confirms it.")
add(k="table", chip=T3, title="The Storm Replayed", head=["Time", "What happens", "Who or what"], rows=[
    ["02:10", "Storm logged as a demand with roles and skills", "Duty manager"], ["02:15", "Shortlist from skills, certificates and availability", "Dynamic Teams and hub"],
    ["02:20", "Switching authority status checked", "Authorisation system"], ["02:25", "Two people blocked by rest rules", "Scheduling rules"], ["02:30", "Roster approved with reasons recorded", "Duty manager"]], widths=[1.1, 5.0, 2.7],
    callout="Illustrative timeline: twenty minutes, not a night of phone calls.",
    notes="Go back to the storm slide. The same demand, now in twenty minutes. Note the last step is always a person.")
add(k="quiz", chip="Case Question 3", title="The Lapsed Authority", q="At 02:20 the proposal lists a technician rated Leads for switching programme preparation. The authorisation system shows her switching authority lapsed last week. The duty manager says the storm cannot wait. What happens?",
    opts=["The hub grants her temporary authorisation for the storm", "The proposal keeps her and shows a warning for the manager to override", "The team leader removes the rule so the roster can be finished", "The hub shows the lapsed status, the proposal leaves her off switching-restricted work, and the manager picks an authorised person"], ans=3,
    notes="Expect debate about the storm exception. Anchor on D3 and D6.")
add(k="answer", chip="Answer 3", title="Answer: Status Is Read, Never Granted", letter="D",
    why="The authorisation system owns authority. The hub only shows status, so the roster uses authorised people.",
    fails=["A makes the hub grant authority, which breaks D3.", "B turns a safety gate into a warning someone can click through.", "C removes a safety rule to meet a deadline."],
    remember="The hub reads. It never grants.", notes="Michael Byrne's question, how was the team chosen, now has a recorded answer.")

# ---------------- Topic 4 ----------------
add(k="divider", chip="Topic 4", title=T4, learn=["Define opportunity types and posting rules", "Match with reasons and give people control", "Check fairness before scaling"],
    notes="The marketplace is a notice board with reasons. It suggests, people decide.")
add(k="cards", chip=T4, title="Five Opportunity Types", cards=[
    ["Project", "A defined piece of work."], ["Short Assignment", "A time-limited move."], ["Mentoring", "A learning relationship."], ["Job", "An open role."], ["Stretch Task", "A small task that builds a skill."]], cols=3,
    callout="An opportunity never promises a job or a pay change.",
    notes="SAP describes personalised learning, career, mentor and dynamic team recommendations. OmniGrid picks the five types it will post.")
add(k="table", chip=T4, title="Posting Governance", head=["Rule", "Design choice"], rows=[
    ["Who may post", "Named roles only"], ["Approval", "Before the opportunity is visible"], ["Required fields", "Skills, hours, location and safety requirements"], ["Expiry", "A date and a withdrawal route"], ["Wording", "No promise of a job or pay change"]], widths=[2.6, 6.2],
    notes="Safety requirements are a required field, so no safety-critical opportunity is posted without them.")
add(k="split", chip=T4, title="Matches With Reasons And Control", left=["A recommendation shows why it was made.", "Filters respect mandatory certificates and location.", "The talent mobility team tunes the matching rules."],
    right_title="Employee Control", right=["Decline a recommendation", "Opt out of recommendations", "No hidden opportunities for a protected reason"],
    notes="Opt-out is a requirement, not a favour. Suppressed recommendations are logged without exposing the reason.")
add(k="flow", chip=T4, title="Apply, Release And Return", steps=[["Apply", "Employee applies; home manager can see it"], ["Release", "Manager decides within a time limit"], ["Select", "Owner selects and gives feedback"], ["Handover", "Work is handed over for the secondment"], ["Return", "Back to the home role at the end"]],
    notes="The release time limit stops good opportunities stalling. Unsuccessful applicants get feedback.")
add(k="cards", chip=T4, title="Fairness By Design", cards=[
    ["Check The Outcome", "Look for any disadvantage to a protected group."], ["Reach Everyone", "Access for people who rarely use a computer."], ["Equal Visibility", "Across countries and shifts."], ["Appeal Route", "For anyone who believes they were overlooked."]], cols=2,
    notes="Fairness is designed in, then measured. Both halves matter.")
add(k="table", chip=T4, title="Fairness Measures", head=["Measure", "Safe rule", "Action"], rows=[
    ["Opportunity visibility by country and shift", "Report only above a minimum group size", "Fix access gaps"], ["Applications by group", "Same minimum size rule", "Review reach"], ["Selection outcomes by group", "Same minimum size rule", "Review rules each quarter"], ["Appeals", "Count and outcome", "Review matching rules"]], widths=[3.5, 2.8, 2.5],
    callout="Minimum group sizes are agreed with the data protection officer and differ by country.",
    notes="No figures are shown on purpose. Group sizes and legal basis vary by country, which is why the fit-gap labels this Conditional.")
add(k="quiz", chip="Case Question 4", title="The Night Shift", q="Giulia's regions show that night-shift technicians rarely see mobility opportunities and apply less. What is the best next step?",
    opts=["Hide the report because the groups are small", "Check access for the night shift (devices, time, notifications), adjust the design and rules, then measure again", "Boost recommendations for night shift staff whatever their skills", "Wait a year for more data"], ans=1,
    notes="Fairness is a design loop: look, fix access, measure again.")
add(k="answer", chip="Answer 4", title="Answer: Fix Access, Then Re-Measure", letter="B",
    why="The gap is probably about reach. Fixing access respects both skills and fairness.",
    fails=["A hides a signal the data protection officer asked for.", "C breaks the skill match and treats people as a group.", "D delays a fix for people who are missing out now."],
    remember="Measure, fix, measure again.", notes="Link to design area AR23 and the appeal route.")

# ---------------- Topic 5 ----------------
add(k="divider", chip="Topic 5", title=T5, learn=["Set permissions, privacy and audit", "Keep people in charge of AI inferences", "Check fit-gap and prove value"],
    notes="The last topic holds the platform rules that make the first four safe to run.")
add(k="table", chip=T5, title="Permissions And Privacy By Country", head=["Control", "Design"], rows=[
    ["Role-based access", "Skills, ratings, portfolios and certificates"], ["Field-level limits", "Sensitive attributes restricted"], ["Lawful basis", "Per country, for skills and aspirations"], ["Retention", "Portfolio data removed for leavers"], ["Audit", "Changes and access to sensitive data logged"]], widths=[2.8, 6.0],
    callout="Works council consultation comes before ratings drive staffing (dependency D2).",
    notes="Kofi Asante, the data protection officer, signs off the lawful basis per country. This is not legal advice.")
add(k="flow", chip=T5, title="People Approve AI Inferences", steps=[["AI Proposes", "A skill with its source"], ["Person Reviews", "Employee or steward"], ["Accepted", "Counts in the profile"], ["Rejected", "Logged, not shown"], ["Audit", "Who, when and why"]],
    callout="Governance gate (D4): no inferred skill counts until a person accepts it.",
    notes="This answers the vendor demo question in Case Question 5.")
add(k="cards", chip=T5, title="Twelve AI Use Cases, Three Autonomy Levels", cards=[uc_card("A1", "Advise"), uc_card("A2", "Act After Approval"), uc_card("A3", "Act Within Stated Limits")], cols=3,
    callout="Each use case lists what it never does. Humans stay accountable.",
    notes="The twelve agents are in the delivery pack. Autonomy levels follow the sla-case-usecases definitions. Every agent has a named owner.")
add(k="layers", chip=T5, title="Integration Landscape", layers=[
    ["Users", ["Field and plant", "Office", "Union representatives"]], ["Experience", ["Portfolio", "Marketplace", "Dynamic Teams"]],
    ["Talent Intelligence Hub", ["Skills library", "Attributes", "Certificates"]], ["Integration", ["Employee Central", "Learning", "Authorisation", "Rotas"]]],
    callout="Conditional: confirm each integration in your tenant. Authorisation and rotas stay systems of record.",
    notes="Four layers, no logos. Ask learners which integration they would test first. Answer: the authorisation system.")
add(k="table", chip=T5, title="Fit-Gap At A Glance", head=["Need", "Label", "Decision"], rows=[[f[0], f[2], f[3]] for f in [FITGAP[2], FITGAP[3], FITGAP[6], FITGAP[8], FITGAP[9], FITGAP[10]]], widths=[4.4, 2.0, 2.4],
    callout="Twelve needs in the case pack. Nothing here is tenant-tested.",
    notes="Show six of the twelve rows. The two Governance gates are the ones executives must understand.")
add(k="quiz", chip="Case Question 5", title="The Vendor Demo", q="A demo shows an AI agent that adds inferred skills straight to profiles to save time. The data steward asks whether to switch it on for all 38,000 staff. What is the right answer?",
    opts=["Yes, inferred skills are more complete", "Yes, but only for managers' direct reports", "No: each inferred skill waits for the person or a steward to accept it, and the review is logged", "No: AI must never touch skills data"], ans=2,
    notes="Avoid both extremes. AI helps. People approve.")
add(k="answer", chip="Answer 5", title="Answer: People Approve, AI Helps", letter="C",
    why="Inferences speed up data capture while a person stays accountable (D4).",
    fails=["A and B skip the human review, so errors reach official profiles.", "D throws away a useful assistant and the time it saves."],
    remember="AI proposes. People approve.", notes="Tie back to the audit log requirement.")

# ---------------- Closing ----------------
add(k="process", chip="End To End", title="From Strategy To Next Wave", steps=["Strategy And Owners", "Library And Competency Decisions", "Portfolio Launch", "Team Rules", "Marketplace Rules", "Fairness And Privacy Checks", "Test And Release", "Measure And Next Wave"],
    callout="Three waves: Define and configure first, then protect, then prove.",
    notes="Use this as the project storyboard. Waves 1 to 3 follow the requirement forms in the pack: Define and own, Configure, Protect, Prove.")
add(k="table", chip="Ownership", title="Who Owns What", head=["Area", "Business owner", "Support"], rows=[
    ["Skills library", "Anjali Das, Talent Mobility and Skills Lead", "Talent architecture"], ["Certificates and authorisation", "Dr. Amina Yusuf, Network Authorization and Safety Director", "Authorisation system owner"],
    ["Privacy and fairness", "Kofi Asante, Data Protection Officer", "Security and permissions (Hamid Rezaei)"], ["Records and data quality", "Carmen Ortega, Learning Records and Data Owner", "Integration team"],
    ["Team rules", "Lars Nyman, Water Operations Manager", "Scheduling system owner"], ["Release and value", "Eva Horvat, Test and Release Lead", "Finance partner (Olav Kristiansen)"]], widths=[2.4, 4.0, 2.4],
    notes="Personas come from the OmniGrid case. Owners are proposals for validation.")
add(k="table", chip="Cheat Sheet", title="Cheat Sheet Of Limits", head=["Limit", "What to do"], rows=[
    ["The hub shows authorisation status. It never grants it.", "Keep the authorisation system as the source (D3)"], ["Team OKRs need Performance and Goals", "Confirm licensing before design"],
    ["AI inferences are not facts", "A person accepts each one (D4)"], ["Rest rules always win", "Never override them in a proposal (D6)"],
    ["Recommendations are suggestions", "Show a reason and allow opt-out (D7)"], ["SAP changes names and releases", "Re-check release notes each quarter"]], widths=[4.6, 4.2],
    notes="A one-page memory aid. Hand it out on paper if you can.")
add(k="stats", chip="Value", title="Value Measures And Waves", stats=[["Time", "To confirm a qualified crew"], ["Coverage", "Skills coverage by job family"], ["Fill Rate", "Internal fill rate for opportunities"], ["Currency", "Certificates current, not lapsed"]],
    callout="Illustrative measures. Targets are set by the business, not by this deck.",
    notes="No numbers are promised. The business sets targets in Discover and measures each wave.")
add(k="cards", chip="Lessons", title="Lessons Learned", cards=[
    ["Start With Owners", "No owner, no library item."], ["Decide Before You Load", "816 items need 816 decisions."], ["Keep Authority Outside", "The hub reads and never grants."], ["Explain Every Match", "A reason builds trust."], ["Measure Fairness First", "Before each wave."]], cols=3,
    notes="Ask each learner to pick the lesson they would argue for in their own organisation.")
add(k="table", chip="Resources", title="Resources", head=["Resource", "Where"], rows=[
    ["Case pack", "OmniGrid Talent Intelligence case page"], ["500 requirements", "Requirements table and CSV"], ["Talent architecture", "Job Roles page and workbook"],
    ["Certifications", "SAP certification and training page"], ["AI libraries", "Prompt library and skill library"], ["SAP sources", "SAP News and SAP product pages listed in the case"]], widths=[3.0, 5.8],
    notes="Everything is in the case pack. SAP pages change, so use the Sources section for the dates checked.")
add(k="closing", title="Thank You", sub="Choose one track and run its scripted scenario in your own tenant.", line="OmniGrid Utilities Ltd. is fictional. Illustrative learning architecture, not a live SAP product. © SuccessLabs Academy.",
    notes="Close with the one thing each learner will do next week. Invite questions in the community.")
