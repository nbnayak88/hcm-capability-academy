# OmniWorks Air Services — SmartRecruiters Careers Site

**Plan and Lovable vibecoding prompt** · Extension of GICS03 OmniWorks Industrial Systems Ltd. case study (HR02 · Architecting Autonomous Talent Acquisition) · Industrials → Transportation → Passenger Airlines (GICS 20302010)

> All company facts, people and events are fictional or illustrative. Numbers on the site are placeholders until the airline baseline is defined in the case. Approved By: SuccessLabs Academy Board Members.

---

## 1. Why this exists

The OmniWorks case now includes **OmniWorks Air Services**, a passenger-airline subsidiary (country, legal name and licensing still to be decided in the case). The airline continues the HR02 Autonomous Talent Acquisition story on **SmartRecruiters**. A recruiting platform needs a candidate-facing front door, so this plan defines a public **careers site** that learners can build, demo and then wire to SmartRecruiters in the lab.

Learning outcomes for the bootcamp:

1. See how a branded careers site sits in front of SmartRecruiters (postings, apply, talent community).
2. Design job-family navigation for an airline workforce: pilots, cabin crew, engineering and maintenance, airport and ground operations, corporate, early careers.
3. Practise the architecture decision: **headless careers site + SmartRecruiters Posting API** versus the SmartRecruiters-hosted career site.
4. Practise vibecoding: write a prompt that produces a coherent product, then iterate in small, testable steps.

## 2. Inspiration analysis (what we learn from Etihad Airways careers, without copying)

Observed on https://careers.etihad.com/ (structure and UX only):

| Pattern observed | What it teaches | How OmniWorks Air does it differently |
| --- | --- | --- |
| Single landing page that routes to an external job board | The brand site and the ATS can be separate; the site is a funnel | We build our own job browser inside the site, fed by the SmartRecruiters Posting API, so candidates never feel the hand-off |
| Top nav by audience ("Teams", "Find Jobs", "My Profile") | Airline candidates self-identify by job family first | Same idea, with our own family names and a "Group careers" door to Cargo and Aerospace sister entities |
| Emotional hero with one headline and one primary action | One action per section keeps conversion high | Illustrated flight-path hero (no stock crew photo), search bar inside the hero |
| Team cards, "Journey to 2030" stat cards | Show the future, not only the vacancies | Skipped on purpose: the template forbids invented numbers, so we use icon tiles with approved or placeholder values |
| Roadshow events list with Register links | Airlines recruit in person at scale | "Meet us" events with filter by city and job family, and a calendar download |
| Closing banner with Explore Jobs and Talent Community | Two CTAs: apply now or stay in touch | Search jobs is the single main action; Talent Community stays inside SmartRecruiters |

**Do not copy:** Etihad logos, name, the "Go beyond" slogan, their photography, their copy, their gold and beige palette, or any trademarked marks. We keep the *information architecture and interaction patterns*, which are generic to airline recruiting, and create our own identity.

## 3. Brand direction for OmniWorks Air Services

- **Name:** OmniWorks Air Services (fictional). Wordmark is text only, with a simple wing-arc glyph drawn in SVG. No existing airline marks.
- **Promise line:** *Rise above the routine.* Sub-line: *Build a flying career on the connected airline.*
- **Palette:** Ink navy `#0B1B33`, horizon teal `#12A5A0`, sunrise amber `#FF9A3C`, cloud `#F4F7FA`, slate text `#334155`. Amber is only for primary actions.
- **Type:** a confident display serif for headlines (for example Fraunces) with a clean sans for body (Inter). One highlighted word per headline in teal or amber for an editorial feel.
- **Imagery:** abstract illustration (flight arcs, route maps, aircraft silhouettes drawn as SVG), generated gradients, no real people's photos, no copyrighted aircraft liveries.
- **Tone:** aspirational and plain. Short headlines, direct address, safety named as a value, never as fine print.
- **Case hooks:** safety first, crew readiness, on-time operations, group collaboration with OmniWorks Aerospace Services and Air Cargo & Logistics. Group CHRO Dr. Anika Shah appears as a "from our people leader" quote.

## 4. Information architecture

```
/                         Home
/jobs                     Job search (keyword, family, country, city, contract type)
/jobs/:id                 Job detail with Apply (SmartRecruiters apply link)
/teams/pilots             Pilots (cadets and experienced)
/teams/cabin-crew         Cabin crew
/teams/engineering        Engineering and maintenance (licensed engineers, technicians)
/teams/airport-ground     Airport and ground operations
/teams/corporate          Corporate (finance, HR, digital, safety, commercial)
/teams/group              Group careers: Air Cargo and Logistics, Aerospace Services, Industrial Systems
/privacy                  Recruitment privacy notice and cookie settings
```

Home sections in order: header → hero with Search jobs → job discovery (demo) → Why join us (icon tiles) → Teams → Hiring process → Winston Chat placeholder → footer.

## 5. SmartRecruiters integration design

Two valid options, both taught in the lab:

| Option | Description | When to choose |
| --- | --- | --- |
| A. SmartRecruiters-hosted career site | Configure the SmartRecruiters career site and link from the brand pages | Fast go-live, least build |
| **B. Headless careers site (this plan)** | Lovable site renders jobs from the SmartRecruiters public Posting API; Apply opens the posting's apply URL | Brand control, SEO, own job-family navigation |

Posting API shape used by option B (verify against current SmartRecruiters developer docs when wiring live):

- List: `GET https://api.smartrecruiters.com/v1/companies/{companyIdentifier}/postings` with `q`, `limit`, `offset`, `country`, `department` filters.
- Detail: `GET /v1/companies/{companyIdentifier}/postings/{postingId}`.
- Candidate-facing, no secret key needed for public postings. Keep `companyIdentifier` in an environment variable. Call through a small server function so the browser does not depend on API CORS behaviour and you can cache results.
- Map SmartRecruiters fields to site fields: `department` → job family, `location.city/country`, `typeOfEmployment`, `experienceLevel`, `jobAd.sections`.
- Talent Community, job alerts and applications stay in SmartRecruiters. The site links to them once approved and never stores candidate data.

Build the site with a **data adapter** so it runs on mock jobs first and flips to live data by changing one setting.

## 6. The Lovable master prompt

This is your standard SmartRecruiters for SAP SuccessFactors career-site template with the OmniWorks Air settings filled in. Copy everything inside the block into Lovable as the first message. The visual direction is deliberately light on text: icons, short labels and clearly labelled image placeholders instead of paragraphs.

````text
Build a responsive, accessible employer career site for OmniWorks Air Services as the candidate-facing experience for our SmartRecruiters for SAP SuccessFactors implementation.

GOAL
Help candidates understand the employer, find relevant jobs, and continue to the correct SmartRecruiters application. Prioritize clarity, trust and ease of use over aggressive marketing.

PROJECT SETTINGS
- Employer: OmniWorks Air Services (fictional passenger airline subsidiary of the fictional OmniWorks Industrial Systems group, created for learning)
- Industry / story: Passenger airline. Approved story: PLACEHOLDER. Use only the tagline "Rise above the routine." and "Find your place on the connected airline."
- Target candidates: PLACEHOLDER countries. Job families: Pilots, Cabin crew, Engineering, Airport and ground, Corporate, Group careers
- Languages: English
- Brand assets and colors: no logo supplied. Use a text wordmark "OmniWorks Air" with a simple wing-arc SVG. Palette: ink navy #0B1B33, teal #0B7F7B, amber #FF9A3C (primary actions only), cloud #F4F7FA. Fonts: Fraunces for headings, Inter for body
- Privacy notice: PLACEHOLDER
- Accessibility / recruiting contact: PLACEHOLDER
- SmartRecruiters career page URL or approved job widget: TO BE PROVIDED
- Mode: DEMO until the integrations are approved and tested.

DESIGN SYSTEM
Use a clean, modern, professional design with generous whitespace, a strong type hierarchy, subtle shadows and rounded cards. Use semantic design tokens and HSL CSS variables, not hard-coded component colors. Ensure readable contrast in light and dark modes. Create a mobile-first layout with 44px minimum touch targets, visible focus states, semantic headings, keyboard navigation and useful alt text. Keep animations subtle and respect reduced-motion settings.
KEEP TEXT LIGHT: one short headline and at most one short sentence per section. Prefer icons, chips, cards and clearly labeled image placeholders over paragraphs. Do not add filler copy.

SITE STRUCTURE
1. Header: employer logo, Jobs, Why Join Us, Teams, Hiring Process and a prominent Search Jobs button. Use simple navigation, not a pressure-based landing-page layout.
2. Hero: a clear employer value proposition, short supporting copy and Search Jobs CTA. Use approved imagery or a clearly labeled placeholder.
3. Job discovery: keyword search, location and job-family filters, a clear results count, job cards, reset filters, and loading, no-results and error states. Cards show only fields supplied by the approved job source, such as title, location, department and work arrangement.
4. Why join: approved employer values, benefits and workplace information. Use placeholders when unverified; do not invent numbers, awards, testimonials or guarantees. Show as four icon tiles with two-to-three-word labels.
5. Teams and career areas: show only approved categories, each linking to filtered jobs where the job source supports it.
6. Hiring process: a simple, accurate sequence marked as illustrative until approved by the recruiting team. Include accommodation support.
7. AI assistance: reserve an optional, clearly labeled area for an approved Winston Chat experience. In demo mode show a nonfunctional placeholder, not a fabricated conversation or hiring assessment. Candidates must have a way to find jobs without AI.
8. Footer: approved privacy notice, accessibility support, recruitment contact, terms and language options where applicable.

JOB DETAIL AND APPLY
Provide a job detail view or link to the SmartRecruiters job ad. Display the title, location, employment type, description, qualifications and salary only when supplied and approved. The Apply button must use the job-specific approved SmartRecruiters destination. Do not build a separate live application form or store resumes or candidate data in Lovable. If an approved destination is unavailable, show 'Application link not connected' and disable the action rather than pretending it works. Handle closed or unavailable jobs clearly.

INTEGRATION BOUNDARIES
SmartRecruiters is the intended source for published jobs and the application experience. SAP SuccessFactors and SmartRecruiters integrations are configured by authorized project teams; the site must not claim to create requisitions, sync HR data, submit applications or enable AI by itself. In demo mode use clearly labeled fictional job records and local filtering. Do not hard-code secrets, credentials or private endpoints in frontend code. Leave a documented integration placeholder for an approved SmartRecruiters job widget or career-page link; verify the available integration method, permissions and licensing with the project team before connecting it. Never expose internal-only jobs publicly.

AI AND PRIVACY
Do not implement candidate scoring, ranking, screening, automated rejection or hiring decisions in the site. Any optional AI chat must use only approved deployment and knowledge sources, disclose AI use where required, include an accessible human support route, and not promise eligibility or outcomes. Apply privacy and consent requirements as approved by legal and the recruiting team. No sensitive information in analytics or logs. Do not invent tracking, job counts, scarcity or social proof.

QUALITY AND PERFORMANCE
Use proper TypeScript types and small maintainable components. Optimize images, eagerly load the hero, lazy-load suitable below-the-fold media, and handle loading and failures. Preserve the existing functionality unless asked to change it. Provide a short implementation summary identifying demo features, missing inputs, and anything requiring platform configuration or approval.
````

Notes on how this differs from the first version of this plan: the earlier draft invented statistics, a leader quote and a built-in Talent Community form. Those are removed because the template forbids invented numbers or testimonials and any candidate-data storage outside SmartRecruiters. Candidate sign-up, job alerts and applications belong in SmartRecruiters.

## 7. Follow-up prompts (send one at a time)

1. **Job discovery:** "Build the job search with keyword, location and job-family filters, results count, reset, and loading, no-results and error states, using fictional demo job records and local filtering only."
2. **Job detail and apply:** "Build the job detail view. Show only supplied fields. The Apply button uses the job's approved SmartRecruiters destination; if none, show 'Application link not connected' and disable it. Handle closed jobs."
3. **Teams and process:** "Build the Teams section linking to filtered jobs, and the Hiring process sequence marked illustrative, with accommodation support."
4. **AI placeholder:** "Add the Winston Chat placeholder area, nonfunctional in demo mode, with a visible 'find jobs without AI' route and a human support link."
5. **Integration placeholder:** "Add a documented integration placeholder for the approved SmartRecruiters job widget or career-page link, with no secrets in frontend code."
6. **Audit:** "Audit accessibility (contrast in light and dark, focus, 44px targets, reduced motion), remove any invented content, and give the implementation summary."

## 8. Acceptance checklist

- [ ] No real airline name, logo, slogan, photo or copy is present.
- [ ] No invented numbers, awards, testimonials, job counts or scarcity.
- [ ] Demo banner and "Demo data" labels are visible; jobs are clearly fictional.
- [ ] Apply is disabled with "Application link not connected" until an approved SmartRecruiters destination exists.
- [ ] No application form, resume upload or candidate data storage in Lovable.
- [ ] Winston Chat area is a labelled, nonfunctional placeholder; jobs can be found without AI.
- [ ] Hiring process is marked illustrative and mentions accommodation support.
- [ ] Light and dark mode pass contrast; 44px targets; visible focus; keyboard walkthrough works.
- [ ] No secrets or private endpoints in frontend code.

## 9. How it fits the case

| Case element | Careers site expression |
| --- | --- |
| Airline subsidiary confirmed; country and licence TBD | Neutral geography in mock data; regulatory notes say "to be confirmed" |
| Crew readiness, qualification currency | Job detail shows licence/medical prerequisites; Early Careers shows readiness stages |
| Shared group capabilities | "Group careers" family bridges Air, Cargo and Aerospace |
| Employing entity vs operational assignment | Each job shows "Employing entity" separately from location |
| Autonomous Talent Acquisition (ATA2) | The career site, SmartRecruiters job source and the Winston Chat placeholder are the candidate-facing touchpoints for later agentic sourcing and screening labs |

## 10. Decisions to confirm

1. Home country and region for the airline (affects currency, languages, nationalisation programmes).
2. Whether Cargo and Aerospace sit in this site's "Group careers" or get their own sites.
3. Whether the lab uses mock data only or a SmartRecruiters sandbox company identifier.
4. Languages (English only, or add a second language with RTL support).

## 11. Companion preview

A static design preview of the Home page (hero, demo job cards, icon tiles, teams, hiring process, Winston Chat placeholder) was built as a Claude design artifact to show the target look before running the Lovable prompt: https://claude.ai/artifact/NS4GHfvfdgMqs8Xa9vGK5C (private to the author until shared).
