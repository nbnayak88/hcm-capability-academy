# -*- coding: utf-8 -*-
"""Content for the OmniGrid Talent Intelligence BootCamp (HR06 bonus case).
Everything here is Illustrative unless a row says Documented by SAP. Nothing is tenant-tested."""

CASE = dict(
    code="OGT", stream="HR06", sector="Utilities", company="OmniGrid Utilities Ltd.",
    slug="omnigrid-talent-intelligence",
    title="OmniGrid Utilities Ltd. | Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace",
    sub="BootCamp | HR06 | Architecting Continuous Learning & Mobility | SAP SuccessFactors Talent Intelligence Hub, Growth Portfolio, Dynamic Teams and Opportunity Marketplace",
    checked="17 December 2026",
)

TRACKS = {
    "A": "Talent Intelligence Hub",
    "B": "Growth Portfolio",
    "C": "Dynamic Teams",
    "D": "Opportunity Marketplace",
    "X": "Platform, Privacy And Value",
}
BENEFIT = {
    "A": "OmniGrid has one trusted skills language",
    "B": "every employee owns and benefits from their own growth",
    "C": "the right qualified people form each team quickly and safely",
    "D": "opportunities reach the right people fairly",
    "X": "the platform stays secure, integrated and valuable",
}
TRACK_SCENE = {
    "A": "a scripted scenario using OmniGrid skills and certificate data",
    "B": "a scripted scenario using a field technician's growth portfolio",
    "C": "a scripted scenario using a storm-response team",
    "D": "a scripted scenario using a live opportunity and three applicants",
    "X": "a scripted scenario using the integrated test tenant",
}

# (id, track, name, choice, persona pool, [5 topics], safety topic indexes)
AREAS = [
 ("AR01","A","Skills-first strategy and governance","Name data stewards and a change process before loading any skill.",["P01","P16","P06","P05"],
  ["the skills-first talent principles for OmniGrid","the data stewards for skills, competencies and certificates","the library change process with effective dates","the link between the skills strategy and the energy transition plan","the rule for what skills data may and may not be used for"],[]),
 ("AR02","A","Skills library and ontology","One governed library of skill families for electricity and water.",["P16","P06","P08","P07"],
  ["the OmniGrid skill families for electricity and water","the skill definitions and proficiency descriptors","the mapping of skills to job families and roles","the alignment with an external skills taxonomy","the merging and retirement of duplicate skills"],[]),
 ("AR03","A","Competency library migration","Decide each of the 816 existing competencies; do not copy them blindly.",["P16","P08","P07","P12"],
  ["the disposition of each of the 816 existing competencies","the mapping of competencies to skills","the behavioural indicators carried forward","the competencies tied to safety-critical work","the cut-over of competency ratings already given"],[3]),
 ("AR04","A","Attribute types, tags and behaviours","Separate technical skills, regulated qualifications and soft attributes.",["P06","P16","P07","P15"],
  ["the attribute types for skills, strengths, work styles, interests and aspirations","the tags that classify items by job family, site and asset class","the behaviours observable at each proficiency level","the safety behaviours such as stop-work and permit adherence","the plain-language descriptions in the languages of the 17 countries"],[3]),
 ("AR05","A","Proficiency, rating scales and rating history","One shared scale, evidence for safety-critical ratings, history kept.",["P16","P04","P03","P15"],
  ["the shared proficiency scale and level meanings","the rule on who may rate: self, manager, assessor or peer","the evidence required before a safety-critical rating","the rating history kept for audit and trend","the calibration of ratings across depots and countries"],[2]),
 ("AR06","A","Certificates, licences and statutory credentials","Regulated credentials live in a certificate library with expiry and source checks.",["P03","P04","P08","P11"],
  ["the certificate library for switching authority, high-voltage, confined space, working at height and water treatment licences","the issue date, expiry date and issuing body for each certificate","the expiry alerts to the holder and the manager","the verification of an uploaded credential at its source","the warning when a person with a lapsed certificate is considered for restricted work"],[0,4]),
 ("AR07","A","Skills data sources, inference and quality","One authoritative source per element; AI inferences are reviewed by a person.",["P08","P13","P07","P12"],
  ["the authoritative source for each skills data element","the feed of learning completions into the skills profile","the skills inferred by AI and the human review before they count","the weekly data quality report on stale, duplicate and incomplete records","the correction route when a person disputes a recorded skill"],[]),
 ("AR08","B","Growth portfolio design and purpose","The employee owns the portfolio; the purpose is growth, not surveillance.",["P01","P16","P10","P15"],
  ["the purpose of the growth portfolio for a field technician and for an office analyst","the content that belongs in the growth portfolio and the content that stays out","the ownership of the portfolio by the employee and who may see it","the launch scope by population and country","the link between the growth portfolio and the career conversation"],[]),
 ("AR09","B","Skills, strengths, work styles and aspirations","Employees add and confirm; managers approve only where the rule says so.",["P16","P15","P02","P09"],
  ["the skills the employee adds or confirms","the strengths and work styles","the interests and career aspirations","the manager approval of employee-added skills where required","the completeness prompts that never pressure a person"],[]),
 ("AR10","B","Experience and evidence capture","Assignments, sign-offs and storm work become recorded experience.",["P04","P15","P09","P03"],
  ["the work experience captured from assignments and projects","the on-the-job evidence such as signed-off tasks","the storm-response and outage assignments recorded as experience","the external learning and volunteering recorded by the employee","the evidence retention and removal on request"],[]),
 ("AR11","B","Growth recommendations","Recommendations name their reason and never replace a manager's judgement.",["P06","P16","P02","P10"],
  ["the learning recommended from the gap between profile and target role","the mentor recommendations","the stretch assignment recommendations","the reskilling paths from declining roles to renewable and grid-digital roles","the explanation shown with every recommendation"],[]),
 ("AR12","B","Manager and talent partner visibility","Managers see team gaps; they do not see everything about a person.",["P09","P15","P11","P13"],
  ["the manager view of team skills and gaps","the limits on what a manager may see in an employee portfolio","the talent partner view for succession in critical roles","the consent and notice for sharing portfolio data","the union representative view limited to agreed aggregates"],[]),
 ("AR13","B","Frontline access, language and inclusion","Depot staff without a desk can still use the portfolio on paid time.",["P10","P15","P12","P09"],
  ["the access for field staff without a desk or company device","the shared-device and kiosk access at depots and plants","the language and reading level of the portfolio screens","the paid time to complete portfolio and learning activity","the support for employees with disabilities using the portfolio"],[]),
 ("AR14","C","Team demand and purpose","A dynamic team starts from a business demand with a purpose and an end.",["P09","P03","P05","P01"],
  ["the business demand that starts a dynamic team such as storm response, outage restoration, renewable commissioning or a water-quality project","the purpose, duration and success measure of each team","the roles and skills a team needs","the sponsor and the budget owner for each team","the difference between a dynamic team and a formal reporting line"],[]),
 ("AR15","C","Skill-based team composition","Propose people by skills, certificates and availability; a leader decides.",["P16","P09","P03","P07"],
  ["the skill and proficiency rules used to propose team members","the weighting of skills, certificates and availability in a proposal","the internal talent search across business units and countries","the shortlist the team leader reviews before inviting people","the fallback to contractors or partners when internal supply is short"],[]),
 ("AR16","C","Availability, rotas and fatigue limits","Availability comes from rotas and leave; rest rules always win.",["P09","P15","P03","P12"],
  ["the availability data taken from rotas and leave","the share of working time a person may give to a team","the maximum working hours and rest rules for call-out work","the home-role release agreed with the line manager","the conflict rule when two teams ask for the same person"],[2]),
 ("AR17","C","Safety authorisation and agreements in staffing","Authorisation stays in the authorisation system; the hub only checks it.",["P03","P15","P11","P09"],
  ["the mandatory authorisations checked before a person joins a safety-critical team","the switching-restricted-work rule and its handoff to the authorisation system","the collective agreement limits on assignment outside the home role","the union representative consultation records","the supervised-work and buddy rules for people still gaining a qualification"],[0,1,4]),
 ("AR18","C","Team goals, OKRs and tracking","Team objectives link to business goals without double counting performance.",["P01","P05","P09","P14"],
  ["the team objectives and key results linked to business goals","the progress updates by team members","the contribution view for each team member","the link to performance conversations without double counting","the escalation of a stalled team"],[]),
 ("AR19","C","Team closure, release and lessons","Teams end cleanly; experience flows back to each portfolio.",["P09","P16","P10","P12"],
  ["the team closure criteria","the release of people back to home roles","the experience written back to each growth portfolio","the lessons learned captured for the next team","the recognition that follows OmniGrid guardrails"],[]),
 ("AR20","D","Opportunity types and posting governance","Five opportunity types, approved before they are visible, never a job promise.",["P16","P10","P05","P09"],
  ["the opportunity types: project, short assignment, mentoring, job and stretch task","the rule on who may post an opportunity and the approval before it is visible","the required fields: skills, hours, location and safety requirements","the posting expiry and withdrawal","the rule that an opportunity never promises a job or a pay change"],[]),
 ("AR21","D","Matching, recommendations and explanations","Matches are suggestions with reasons; people can opt out.",["P16","P07","P11","P06"],
  ["the match between a person profile and an opportunity","the recommendation shown to the employee with the reason","the filter on mandatory certificates and location","the suppression of recommendations for people who asked not to be recommended","the tuning of matching rules by the talent mobility team"],[]),
 ("AR22","D","Application, selection and release","Home manager release has a time limit; unsuccessful applicants get feedback.",["P09","P10","P02","P12"],
  ["the employee application and its visibility to the home manager","the home manager release decision and its time limit","the selection by the opportunity owner and the feedback to unsuccessful applicants","the handover of work during a secondment","the return to the home role at the end"],[]),
 ("AR23","D","Fairness, bias and inclusion","Check outcomes by group at a safe minimum size; keep an appeal route.",["P11","P15","P10","P01"],
  ["the check that recommendations do not disadvantage a protected group","the access for people who rarely use a computer","the equal visibility of opportunities across countries and shifts","the review of selection outcomes by group at a safe minimum size","the appeal route for a person who believes they were overlooked"],[]),
 ("AR24","X","Permissions, privacy, retention and audit","Role-based access, field limits, lawful basis per country, full audit.",["P13","P11","P08","P14"],
  ["the role-based access to skills, ratings, portfolios and certificates","the field-level restrictions on sensitive attributes","the lawful basis for processing skills and aspirations in each country","the retention and deletion of portfolio data for leavers","the audit logging of changes and of access to sensitive data"],[]),
 ("AR25","X","Integration, release, adoption and value","Integrate HR, learning and authorisation; measure value, then decide the next wave.",["P14","P05","P07","P01","P12","P13"],
  ["the integration of core HR, learning and the authorisation system with the hub","the release and regression test cycle for quarterly SAP updates","the adoption plan for field, plant and office populations","the measures: skills coverage, time to staff a team, internal fill rate and certificate currency","the roadmap and the go or no-go decisions for the next wave"],[]),
]

# forms: (stage, priority, verify, activate phase, wave)
FORMS = [
 ("Define and own","Must","Inspection","Explore","Wave 1"),
 ("Configure","Must","Test","Realize","Wave 1"),
 ("Protect","Should","Test","Realize","Wave 2"),
 ("Prove","Should","Demonstration","Deploy","Wave 3"),
]

PRODUCTS = [
 ("SAP SuccessFactors Talent Intelligence Hub","Skills library, attributes library and skills ontology; the shared skills language","Documented by SAP"),
 ("SAP SuccessFactors Growth Portfolio","Employee-owned library of skills, strengths, work styles, passions and aspirations, part of the hub","Documented by SAP"),
 ("SAP SuccessFactors Dynamic Teams","Teams that exist beyond the hierarchy, with OKRs when Performance and Goals is used","Documented by SAP"),
 ("SAP SuccessFactors Opportunity Marketplace","Matches people to learning, mentors, assignments and teams using skills","Documented by SAP"),
 ("SAP SuccessFactors Learning","Learning recommendations aligned to growth portfolio and skills","Documented by SAP"),
 ("SAP SuccessFactors Employee Central","Source of job, position, organisation and location data","Conditional"),
]

USECASES = [
 ("01","Skills Inference Reviewer","A2 Act After Approval","P16",["AR07","AR02"],"Proposes skills from learning history and assignments, each with its source, for the employee and a steward to accept or reject.","Write an inferred skill into an official profile without a person's approval."),
 ("02","Competency Mapper","A1 Advise","P16",["AR03"],"Suggests a retain, merge, convert or retire decision for each of the 816 competencies, with reasons.","Retire or change any competency; the steward decides."),
 ("03","Certificate Expiry Watcher","A3 Act Within Stated Limits","P03",["AR06"],"Sends expiry reminders to the holder and manager and lists certificates about to lapse.","Mark a person authorised or unauthorised; it only reminds and reports."),
 ("04","Growth Portfolio Coach","A1 Advise","P16",["AR08","AR09","AR10"],"Helps an employee describe skills, strengths and aspirations in plain words and suggests what to add.","Add anything to the portfolio without the employee's confirmation."),
 ("05","Pathway Recommender","A1 Advise","P06",["AR11"],"Suggests learning and reskilling paths from declining to growing roles with the reason shown.","Promise a role, a promotion or a pay change."),
 ("06","Dynamic Team Composer","A1 Advise","P09",["AR14","AR15"],"Proposes a shortlist for a team from skills, certificates and availability for the leader to review.","Invite people or assign them without the leader's decision."),
 ("07","Storm Crew Roster Assistant","A2 Act After Approval","P09",["AR16","AR17"],"Drafts a call-out roster that respects authorisations, rest rules and agreements for the duty manager to approve.","Override a rest rule, an authorisation check or an agreement limit."),
 ("08","Opportunity Matcher","A1 Advise","P16",["AR21"],"Recommends opportunities to employees with the reason for each match.","Hide an opportunity from a person for a protected reason."),
 ("09","Opportunity Post Drafter","A2 Act After Approval","P10",["AR20"],"Drafts an opportunity posting from a request; the owner approves before it is visible.","Publish a posting or state a promise of a job or pay."),
 ("10","Fairness Monitor","A3 Act Within Stated Limits","P11",["AR23"],"Reports selection and visibility outcomes by group at a safe minimum size.","Change recommendations or decisions; it only reports."),
 ("11","Data Quality Steward Agent","A3 Act Within Stated Limits","P08",["AR07","AR24"],"Reports stale, duplicate and incomplete skills records weekly and logs the corrections made by people.","Correct or delete a record itself."),
 ("12","Marketplace Value Narrator","A1 Advise","P05",["AR25"],"Writes a plain-words monthly narrative of the value measures with the numbers behind each claim.","State a result without the figure and its source."),
]

FITGAP = [
 ("One shared skills library and attributes library","Talent Intelligence Hub","Documented by SAP","Use standard","Steward model and naming rules are OmniGrid design choices."),
 ("Skills ontology aligned to a taxonomy","Talent Intelligence Hub","Conditional","Confirm in tenant","Confirm the taxonomy and release in the tenant before design."),
 ("Disposition of 816 existing competencies","Talent Intelligence Hub","Limit noted","Migrate by decision","Competency library is loaded and the skills library is empty; a mapping plan is needed."),
 ("Regulated certificate library with expiry","Talent Intelligence Hub","Conditional","Confirm in tenant","Certificate library is empty; confirm fields and alerts in the tenant."),
 ("Employee-owned growth portfolio","Growth Portfolio","Documented by SAP","Use standard","Launch scope and visibility are design decisions."),
 ("Learning recommendations from profile","Learning with Growth Portfolio","Documented by SAP","Use standard","Check content tagging for utility courses."),
 ("Teams beyond the hierarchy with objectives","Dynamic Teams","Documented by SAP","Use standard","OKRs need Performance and Goals; confirm licensing."),
 ("Skill-based matching to teams and assignments","Opportunity Marketplace","Documented by SAP","Use standard","Matching rules and opt-out need governance."),
 ("Rota and fatigue limits when staffing a call-out","Dynamic Teams with workforce scheduling","Conditional","Integrate or extend","Hours, rest rules and rotas stay in the scheduling system; confirm the integration."),
 ("Switching-restricted-work authorisation","Authorisation system of record","Governance gate","Keep outside the hub","The hub checks status; it never grants authorisation."),
 ("AI-inferred skills enter an official profile","Talent Intelligence Hub","Governance gate","Human review required","A person approves each inference before it counts."),
 ("Fairness reporting by group","Opportunity Marketplace and analytics","Conditional","Design report","Minimum group size and legal basis differ by country."),
]

DECISIONS = [
 ("D1","Skills before competencies","Build the skills library first and convert competencies by decision; do not copy 816 items as skills."),
 ("D2","One owner per item","Every library item, tag and attribute type has a named business owner."),
 ("D3","Authorisation stays outside the hub","The hub shows status from the authorisation system and never grants permission."),
 ("D4","People approve AI inferences","No inferred skill counts until the person or a steward accepts it."),
 ("D5","Portfolio is the employee's","Managers see agreed views only; the employee sees who can see what."),
 ("D6","Rest rules win","Team and roster proposals never override working-time and rest rules."),
 ("D7","Matches are suggestions","Recommendations show a reason, can be declined and never promise a job."),
 ("D8","Prove fairness before scaling","Check outcomes by group at a safe minimum size before each wave."),
]

ACTIVATE = [
 ("Discover","Skills-first strategy, business case, scope by track","Sponsor sign-off on tracks and measures"),
 ("Prepare","Charter, stewards, data sources, tenant access","Stewards named and library change process agreed"),
 ("Explore","Fit-gap, library design, competency disposition, rules for teams and marketplace","Design areas AR01 to AR25 reviewed"),
 ("Realize","Configure hub, portfolio, teams, marketplace; integrations; test","Scripted scenarios passed for all four tracks"),
 ("Deploy","Cutover, training, adoption plan, hypercare","Go or no-go with fairness and safety checks"),
 ("Run","Data quality cadence, quarterly SAP updates, value measures","Next wave decision"),
]

RAID = [
 ("R1","Risk","Competency migration copies noise into the skills library","High","Disposition decision per item (AR03); steward review"),
 ("R2","Risk","Hub status mistaken for work authorisation","High","Decision D3; label status as read-only from the authorisation system"),
 ("R3","Risk","Low field adoption because staff lack devices or time","Medium","Kiosks, paid time and language support (AR13)"),
 ("R4","Risk","Recommendations seen as unfair or opaque","Medium","Reasons shown, opt-out, fairness reporting (AR21, AR23)"),
 ("A1","Assumption","Authorisation and rota systems expose status through an integration","Medium","Confirm in Explore; otherwise manual check stays"),
 ("I1","Issue","Skills library is empty and certificate library is empty at start","High","Load plan in Realize with stewards"),
 ("D1","Dependency","Performance and Goals needed for team OKRs","Medium","Confirm licensing before design of AR18"),
 ("D2","Dependency","Works council consultation before ratings drive staffing","High","Consultation record (AR17, AR24)"),
]

SOURCES = [
 ("SAP News: growth portfolio, dynamic teams and Opportunity Marketplace","https://news.sap.com/?p=199314"),
 ("SAP News: talent intelligence hub generally available","https://news.sap.com/?p=212531"),
 ("SAP News: talent intelligence hub, growth portfolio, skills ontology and dynamic teams","https://news.sap.com/?p=204482"),
 ("SAP: SAP SuccessFactors Opportunity Marketplace","https://www.sap.com/hk/products/hcm/opportunity-marketplace.html"),
 ("SAP blog: skills intelligence and talent development","https://www.sap.com/canada/blogs/skills-intelligence-talent-development"),
 ("SAP: talent management and dynamic teams OKRs","https://www.sap.com/bulgaria/products/hcm/talent-management.html"),
]

CROSS_TESTS = [
 ("Privacy and lawful basis","Confirm a user without the right role cannot open another person's portfolio or ratings in any country."),
 ("Safety-critical gate","Confirm a person with a lapsed mandatory certificate cannot be placed on a safety-critical team by the hub."),
 ("Accessibility and mobile","Confirm the portfolio and marketplace work on a phone, a shared kiosk and with a screen reader."),
 ("Peak load","Confirm team search and matching stay usable when a storm triggers many searches at once."),
 ("Audit trail","Confirm every library, rating and access event appears in the audit log with who, when and why."),
 ("Quarterly release regression","Confirm scripted scenarios for all four tracks pass again after an SAP quarterly update."),
]
