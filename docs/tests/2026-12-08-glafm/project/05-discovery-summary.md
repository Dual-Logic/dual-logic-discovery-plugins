# 05 Discovery summary: Great Lakes Association of Facility Managers
Date: 2026-12-08 · Based on: 00-organization-profile.md, 01-direction.md, 02-operating-model.md, 03-work-and-time.md, 04-people-and-ai.md · Not covered: the five leader interview briefs (planned for December, not yet added); events covered only in part in 03; education, chapters, finance and marketing work not timed in 03

## In one paragraph
GLAFM wants to raise member retention from 81% to 86%, grow non-dues revenue by about 15%, and cut certification turnaround from about 3 weeks to under 1 week. Time goes mostly to the member services inbox (about 600 emails a week, about 35% about CE credits), renewal calls from October to January, and certification eligibility review, which peaks at about 94 hours a month in March and April. AI is already working in three places, all built by staff: the education manager's course description project, a webinar-to-blog prompt in marketing, and member reply templates in member services. The three strongest places to start are a document pre-check for certification reviewers, staff-approved draft replies to CE credit and routine member emails, and a list of members at risk of lapsing to focus renewal calls. The second and third depend on settling what member information can go into Claude, and the third waits on the May AMS go-live.

## Direction
- Targets (from 01), the #1 and why: (1) member retention from 81% to 86%; (2) non-dues revenue (education and conference sponsorship) up about 15%, baseline not shared; (3) certification turnaround from about 3 weeks to under 1 week. Retention is #1 because it is the most revenue (dues are about 45% of revenue, per 02), it has not moved in four years, and keeping members makes the other goals easier. Note: 02 says the retention figure itself is not trusted, because the AMS and finance produce different numbers.
- Constraints that matter most: pilots in one or two teams in Q1; nothing that touches the AMS until after the May go-live; member personal data and board material stay out of AI tools; no room in the spring rush (March and April), some room in January and February; leadership's main fear is wrong answers to members about CE credits or certification, after the 2024 website chatbot.
- Already in motion (excluded): AMS upgrade to the vendor's cloud version (go-live May, IT manager); new website (launched October, complete); LMS contract renewal (spring, education director with IT, rough).

## How we work
- Who we serve, what we deliver: individual members (~6,200), corporate members (~300 organizations), certification candidates (~900 applications a year, many non-members), conference sponsors and exhibitors (~120), and 14 volunteer chapters in 8 states. We deliver membership benefits, the CFMx certification, education (~60 on-demand courses, ~2 live webinars a month), the annual conference (September, ~1,800 attendees), chapter events and state-level advocacy updates.
- Stages: 1 Attract (marketing/comms, chapters; website, HubSpot) → 2 Join (member services; online join form, AMS) → 3 Onboard (member services; HubSpot welcome emails, manual corporate calls) → 4 Engage (education, events, chapters; LMS, Zoom, AMS for CE credits) → 5 Renew (member services, finance; AMS invoices, reminder emails, renewal calls) → 6 Certify (certification team, exam vendor; Access database, email, exam vendor portal). The annual conference runs as its own line (events team; Cvent; sponsors in a spreadsheet). Support: finance (3; QuickBooks, AMS), IT (2; Microsoft 365, AMS admin), communications (4; HubSpot, website CMS), HR (1; payroll outsourced).
- Where information lives outside systems; where it's re-keyed; what isn't trusted: outside systems are the sponsor tracker spreadsheet, chapter rosters in each chapter's Google Sheet, certification reviewer notes in email, and CE credit approvals on a shared drive. Re-keyed: certification applications typed from PDF into Access; Cvent attendance into the AMS by a weekly CSV import that often fails; chapter rosters reconciled with the AMS by hand each quarter. Not trusted: retention (AMS and finance disagree) and CE credit totals (failed imports leave attendance missing).

## Where the time goes
| Area | Work | Time per month | What breaks |
|---|---|---|---|
| Member services | Member emails and inquiries (~600 a week, ~35% CE credit questions; 4 people) | ~130 to ~650 hrs (2,600 emails × 3 to 15 min). The upper end is more than four people's working hours [to confirm: a one-week count by email type] | CE credits missing when the Cvent import fails; staff dig through Cvent and the shared drive |
| Member services | CE credit emails alone (~210 a week) | up to ~227 hrs at the upper end (210 × 4.33 × 15 min); lower end not given | Same as above; answers must be right after the 2024 chatbot |
| Member services | Renewal reminder calls (2 people, ~10 hrs a week each) | ~87 hrs a month, October to January only (10 × 4.33 × 2) | Lapsed-member follow-up rarely happens; a corporate membership lapsed with no call for about three months |
| Member services | Corporate invoice re-check | Not given | Seat counts often wrong; a manager checks each invoice by hand |
| Certification | Eligibility review (3 reviewers, ~45 min each, 2025 time study) | ~56 hrs on average; ~94 hrs in March and April | Weekend work in the spring rush; candidates wait about 3 weeks |
| Certification | Re-typing applications into Access (coordinator, ~10 min each) | ~12.5 hrs on average; ~21 hrs in March and April | Re-keying from PDF |
| Certification | Follow-up for missing items (~15 a month) | Not given | Adds about a week for ~20% of applications |
| Events | Sponsor and exhibitor follow-up (1 person, ~120 sponsors) | Not given | Renewals followed up late |
| Exec | Monthly board report (CEO and COO) | Not given | Senior people hand-edit and pull numbers from spreadsheets |

## AI today
- In real use (examples): the education manager's Claude project that drafts course descriptions and learning objectives (3 people, weekly); the marketing coordinator's prompt that turns webinar transcripts into blog posts (every webinar, about twice a month); the member services lead's saved reply templates (her only, daily, rough guess); the COO's own daily use (a board memo draft, a vendor contract summary, an AMS-upgrade notes project). About 20 Claude seats; Copilot Chat (free) for all staff. No use seen in finance or certification.
- Champions: education manager (education), marketing coordinator (marketing and comms), member services lead (member services). None yet for events, certification or finance.
- Guardrails, and gaps: AI use guidelines (spring); Claude approved; member personal data and board material stay out; IT manager approves new tools. Gaps: some staff use personal ChatGPT accounts and what goes into them is unknown; staff ask the COO what information can go in, and the COO isn't always sure; no path for a home-built tool to become supported beyond sharing it on Teams; one lunch-and-learn, nothing since.
- Concerns: leadership fears wrong answers to members about CE credits or certification; member services staff ask whether AI is meant to replace them; certification staff are nervous about AI near eligibility decisions.

## Opportunity shortlist
Scores are 1 to 3. Ranked by total, ties broken by value; where total and value both tie, the validated candidate ranks first. Every item is a hypothesis until Dual Logic has looked at the data and systems.

| # | Opportunity | Stage | Kind of work | Who could build it | Valuable | Ready | Contained | Base | Confidence |
|---|---|---|---|---|---|---|---|---|---|
| 1 ★ | Pre-check certification application documents for reviewers: pull education, experience and references from the PDFs and flag gaps against the handbook rules; the reviewer still decides | 6 Certify | Documents and rule; the decision stays a judgment within limits, hard cases a human call | Custom build (a shared Claude project with the handbook rules may be enough for a pilot [to confirm]) | 3 | 2 | 3 | 2 | Validated for review time (2025 time study); hypothesis for the rest |
| 2 ★ | Draft replies to CE credit and routine member emails for staff to approve, built from CE policy, event approvals and the member services lead's templates | 4 Engage (CE credits), handled by member services | Documents and rule; partial attendance is a judgment within limits | Champion sharing a Claude project and templates (member services lead), then a no-code link to the inbox later | 3 | 2 | 2 | 3 | Hypothesis |
| 3 ★ | List members at risk of lapsing and personalize renewal reminders, so renewal calls go to the right people | 5 Renew | Rule and judgment within limits | Custom build after the May AMS go-live | 3 | 1 | 2 | 3 | Hypothesis |
| 4 | Make the education manager's course description project sturdier and share it across the education team | 4 Engage (education) | Documents | Champion sharing a Claude project (education manager) | 1 | 3 | 3 | 2 | Hypothesis (use is evidenced: 3 people weekly; no time figures) |
| 5 | Draft sponsor and exhibitor renewal follow-ups from the sponsor tracker | Conference line | Documents | The person themselves with some training | 2 | 2 | 3 | 1 | Hypothesis |

Totals: #1 10, #2 10, #3 9, #4 9, #5 7.

**1. Certification document pre-check**
- Time today: eligibility review ~56 hrs a month on average, ~94 hrs in March and April (75 or 125 applications × 45 min, 2025 time study), shared by 3 reviewers; plus ~12.5 to ~21 hrs of re-typing by the coordinator.
- Where the time would go and how we'd see it: candidate outreach to grow applications, seen in application numbers; and no weekend work in the spring rush.
- Target served: certification turnaround under one week (target 3).
- Scoring notes: ready 2 because staff are nervous about AI near eligibility decisions and no one in certification uses AI yet; candidate documents may count as personal data under the guidelines [to confirm]. Contained 3 because reviewers keep the decision.
- First step: in January, have the certification manager and one reviewer test a pre-check on a handful of past applications against the handbook rules, so it is ready before the March rush.

**2. Draft replies to CE credit and routine member emails**
- Time today: member emails ~130 to ~650 hrs a month across 4 people; CE credit emails up to ~227 hrs a month at the upper end. The range is too wide to plan on [to confirm: a one-week count by email type].
- Where the time would go and how we'd see it: calls to at-risk members and new member orientation calls, seen in retention.
- Target served: member retention (target 1).
- Scoring notes: ready 2 because a member's email carries their name and member number, which likely counts as member personal data under the guidelines (COO's rough guess); drafts may need identifiers removed until the rule is settled. Contained 2 because the CE path depends on Cvent attendance that the failed import leaves missing. Staff approve every draft, because of the 2024 chatbot.
- First step: share the member services lead's templates with the other inbox staff and add the CE policy and event approvals as a shared Claude project, with no member details going in.

**3. At-risk list and personalized renewal reminders**
- Time today: renewal calls ~87 hrs a month from October to January (2 people × ~10 hrs a week).
- Where the time would go and how we'd see it: calls to members most likely to lapse, plus lapsed-member follow-up that rarely happens today, seen in retention.
- Target served: member retention (target 1); also the "which members are at risk" decision in 01.
- Scoring notes: ready 1 because it needs AMS renewal and engagement data (nothing touches the AMS before the May go-live), the retention figure is not trusted, and member personal data rules apply. It fits the next renewal season (October).
- First step: agree one retention figure between the AMS and finance, and define "at risk" in plain terms, before May; build after the go-live.

Also considered:
- First draft of the monthly board report (Exec; valuable 2, ready 1, contained 2, base 2; total 7). Board material stays out of AI tools under the guidelines; the COO's rough guess is that the report counts as board material. Revisit once the rule is clearer.
- Webinar-to-blog prompt (marketing): already in use; no target or time figure ties to it. Keep as a champion example.
- Fix the Cvent-to-AMS CE credit import: touches the AMS before May [to confirm: whether the AMS upgrade covers it].
- Corporate invoice seat-count check and chapter roster reconciliation: no time figures, and both touch the AMS.
- AMS data clean-up: excluded, already part of the AMS upgrade.

## What time back is for
| Area | More of | How we'd see it |
|---|---|---|
| Member services (shortlist #2, #3) | Calls to at-risk members before they lapse; new member orientation calls | Retention |
| Certification (shortlist #1) | Candidate outreach to grow applications | Application numbers; no weekend work in the spring rush |

## Open questions for Dual Logic
- What member and candidate information can go into Claude, and in which form? This decides how #1, #2 and #3 are built. Staff and the COO have asked for clearer rules.
- Does reading an AMS export (not writing to the AMS) count as touching the AMS before the May go-live? (COO's rough guess: reading an export is probably fine; anything needing IT time before May is not.)
- Which retention figure is right, the AMS's or finance's? The 81% baseline depends on it.
- How the 600 weekly member emails split by type and time; the current range (3 to 15 minutes) gives ~130 to ~650 hrs a month.
- Missing times: corporate invoice re-check, missing-item follow-ups, renewal reminder emails, corporate welcome calls, sponsor follow-up (events director).
- Non-dues revenue baseline, not shared.
- The five leader interview briefs, due in December: add them and re-check the shortlist.
- Whether the Cvent-to-AMS import is fixed as part of the AMS upgrade.

## Operating model visual (Mermaid fallback)
```mermaid
flowchart LR
  subgraph Serve[Who we serve]
    C1[Individual members ~6,200]
    C2[Corporate members ~300 orgs]
    C3[Certification candidates ~900 apps/yr]
    C4[Sponsors and exhibitors ~120]
    C5[Chapters 14 in 8 states]
  end
  S1[1. Attract<br/>Marketing/comms; chapters<br/>Website, HubSpot] --> S2[2. Join<br/>Member services<br/>Join form, AMS] --> S3[3. Onboard<br/>Member services<br/>HubSpot; corporate calls] --> S4[4. Engage<br/>Education, events, chapters<br/>LMS, Zoom, AMS] --> S5[5. Renew<br/>Member services, finance<br/>AMS invoices, emails, calls] --> S6[6. Certify<br/>Certification team; exam vendor<br/>Access, email, exam vendor portal]
  Serve --> S1
  CONF[Annual conference line<br/>Events team<br/>Cvent; sponsor spreadsheet]
  subgraph Support[Support functions]
    F1[Finance: QuickBooks, AMS] --- F2[IT: Microsoft 365, AMS admin] --- F3[Communications: HubSpot, CMS] --- F4[HR: payroll outsourced]
  end
  T4{{Time sink: member email, CE credits}} -.-> S4
  T5{{Time sink: renewal calls Oct-Jan}} -.-> S5
  T6{{Time sink: eligibility review}} -.-> S6
  O1((1)) -.-> S6
  O2((2)) -.-> S4
  O3((3)) -.-> S5
  O4((4)) -.-> S4
  O5((5)) -.-> CONF
```
