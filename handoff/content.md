# Content

Every piece of copy on the homepage, section by section, in page order. Taken verbatim from `homepage/index.html` on `main`
(page as of 13e8d4c, 07.12.2026; unchanged since). The copy follows the Comp AI Communication & Strategy Guidelines (Notion, 26.11).

How to read this file:

- `h1`, `h2`, `h3` are the real heading levels in the markup. Eyebrows are `<p>`, not headings.
- **Role** names the type role from `styleguide/typography.md` where it helps.
- Buttons are written as **[Label]** with their target. `#` means the link is a placeholder (see `open-questions.md`).
- Text marked *(JS)* is not in the HTML: a script writes it from a data array. The array is named so you can find it.
- Text marked *(sample)* is working sample data in a product mock-up. It is fine to ship as illustration, but Comp AI should
  confirm it. Text marked **XX** or *(placeholder)* must be filled in before launch.

---

## Page meta

| Field | Value |
|---|---|
| `<title>` | Comp AI homepage *(working title; set the production title)* |
| `meta description` | Comp AI reduces the work between you and compliance, combining AI-native execution with proactive support from experts who understand your growing business. |
| `og:title` | Comp AI: AI-native compliance platform |
| `og:description` | Get compliance-ready faster, with more of the work handled for you. |
| `og:image` | `assets/img/share.jpg` |
| `theme-color` | `#000000` |
| Favicon | `assets/img/logo-mark.svg` |

---

## Announcement bar

Full-width bar above the nav (mint → cyan gradient). Dismissible.

- Tag: `New`
- Text (wide screens): Comp AI raises $34M to build agentic compliance
- Text (narrow screens): Comp AI raises $34M
- Link text: Read the news → `#` *(placeholder: the news post)*
- Close button: aria-label “Close announcement”

## Navigation

- Skip link: Skip to content → `#main`
- Logo (mark + wordmark) → `#` *(home)*, aria-label “Comp AI home”
- Main nav (`<nav aria-label="Main">`): **Product ▾**, **Frameworks ▾**, **Customers ▾**, **Pricing** (`#`), **About ▾**
- Actions: **[Sign in]** → `#`, **[Book a demo]** → `#demo`
- Phone/tablet: **Menu** button (label changes to **Close** when open)
- The markup also holds a dark/light theme toggle (aria-label “Dark mode”); CSS hides it. Not part of the design.

### Mega menu (desktop ≥ 1280)

Column heads are `label-s`; item titles `body-m` with a `body-s` line under them. Every item links to `#` for now.
The product module names are working names until the client confirms the list.

**Product**

| Agents take on the work | Prove it | Connect |
|---|---|---|
| Policies — Written and kept up to date for you | Trust Center — A live, public view of your security | Integrations — 580+ tools, from AWS to Slack |
| Evidence — Collected from the tools you use | Audits — Auditor-ready, audit included | Device agent — Open source, on every laptop |
| Vendor risk — Every vendor reviewed and monitored | Pentests — Penetration tests on your schedule | Expert support — Compliance experts on Slack, replies in minutes |
| Risk assessment — Risks found and scored in context | | For Agents `New` — Comp AI for AI agents and developers |
| Security questionnaires — Answered from your own evidence | | |

Featured card: eyebrow **See it live** · art title “Watch the work / disappear.” · **A 20-minute call on your own stack** ·
See Comp AI write a policy and collect evidence, live. · **Book a demo ›** → `#demo`

**Frameworks**

| Most requested | Also supported |
|---|---|
| SOC 2 — Type I and Type II | ISO 42001 — AI management systems |
| ISO 27001 — Information security management | Framework name — Placeholder until the list is confirmed *(placeholder)* |
| HIPAA — Protect health data | Framework name — Placeholder until the list is confirmed *(placeholder)* |
| GDPR — Privacy for EU personal data | **See all frameworks ›** |

Featured card: **Frameworks overview** · art “Start with one. / Add the next.” · **Same evidence, every framework** ·
Reuse your evidence across frameworks without starting over. · **Explore frameworks ›**

**Customers**

| By company size | Proof (no icons) |
|---|---|
| Startups — Compliance-ready before the big deal | All customer stories — Results in numbers, by industry |
| Mid-market — Hours of manual work back every quarter | Reviews on G2 — What customers say about Comp AI |
| Enterprise — Every framework from the same evidence | Switching from Vanta or Drata — How teams move over |

Featured card: **Customer story** · art placeholder “Customer photo” · **Why Persona AI switched from Vanta to Comp AI** ·
Read the story · mini card: **Customer story** — Result from the story (placeholder) *(placeholder)*

**About**

| Company | Trust (no icons) |
|---|---|
| About us — Who we are and what we're building | Security at Comp AI — How we protect your data |
| Careers — Join the team | Trust Center — Our own live compliance status |
| Press — News and media resources | System status — Uptime and incidents |
| Contact — Talk to our team | |

Featured card: **News** · art “$34M / Series A” · **Comp AI raises $34M to build agentic compliance** · Read the announcement ·
**Read the news ›**

### Phone and tablet menu sheet (< 1024)

Built by script from the mega menu (one source): Product, Frameworks, Customers and About become disclosures listing each
column's head and its item titles (no descriptions). Pricing stays a plain link. Under them: **[Sign in]** → `#`,
**[Book a demo]** → `#demo`.

---

## Hero

Section: `<section class="hero">`.

- Kicker (inside the h1, `eyebrow` style): AI-native compliance platform
- `h1` (`display-xl`, two lines): **Watch the work / disappear.**
- Subline (`lead-l`): Get compliance-ready faster, with more of the work handled for you.
- **[Book a demo ›]** (primary) → `#demo`
- **[See the product]** (secondary) → `#product` *(no element has this id yet)*
- G2 rating: G2 mark + **4.7** + stars + “Read the reviews” → `https://www.g2.com/products/comp-ai/reviews`;
  aria-label “Comp AI is rated 4.7 out of 5 on G2. Read the reviews”. The rating comes from the CMS in production.
- Chip: **Frameworks** SOC 2 · ISO 27001 · HIPAA · GDPR

### Logo table (`aria-label="Customers"`)

- Lead cell: **1,000+** companies, from startups to enterprise
- Logos (SVG, `role="img"` with the name as aria-label): Dub, Persona *(links to the story, ↗)*, Corgi, Transloadit, Unkey,
  Inference, Better Auth, SST, Papermark, OpenCode, Primer, Modash, Dash Social, Assignar
- Persona cell → `https://www.trycomp.ai/case-studies/persona-ai` (aria-label “Persona: read the customer story”)
- Last cell: **All customer stories ↗** → `https://www.trycomp.ai/case-studies`

---

## 02 · The shift

Section: `#shift`.

- Eyebrow: The shift
- `h2` (`display-l`): **Same standards. Different work.** (“Different work.” is the highlighted half)
- Lead: Compliance software moved from spreadsheets to dashboards, but the work stayed with your team. Comp AI changes who does the work.
- Stage switch (`aria-label="Show a stage"`): **Spreadsheets** · **Dashboards** · **Comp AI**
- Stages (ordered list, `title-m` names on desktop and tablet):
  1. **Spreadsheets** — Your team chases every policy, screenshot and vendor form by hand.
  2. **Dashboards** — The tracking moved into an app. The work stayed with your team.
  3. **Comp AI** — Agents take on the work with your company's context. Experts review the decisions that need a person.

### Board (`role="table"`, aria-label “Who does the compliance work”)

Column heads: **The work** · **Who does it** (+ **Time saved** on the Comp AI stage)

| The work | Tool line *(JS, per stage)* | Who does it: stages 1–2 → stage 3 | Time saved bar *(sample)* |
|---|---|---|---|
| Write and update policies | In a spreadsheet / a dashboard / Comp AI | Your team → Comp AI agent | 90% |
| Collect audit evidence | 〃 | Your team → Comp AI agent | 85% |
| Review new vendors | 〃 | Your team → Comp AI agent + Expert review | 70% |
| Assess risk | 〃 | Your team → Comp AI agent + Expert review | 60% |
| Answer security questionnaires | 〃 | Your team → Comp AI agent | 80% |

Foot row: **Standards** SOC 2 · ISO 27001 · HIPAA · GDPR — **Unchanged**

The tool line swaps between “a spreadsheet”, “a dashboard” and “Comp AI” (array `TOOL`). The time-saved values are
`data-saved` on each row and are working values until Comp AI sends real figures.

---

## 03 · Power quote

Section: `.quote-03`, between 02 and 03.

- `h2` (`display-xl`, two lines, the second indented behind a rule): **Comp AI shows / ——— the work.**
- Sub: AI agents learn how your company works and use that context to draft policies, gather evidence, review vendors and assess risk.

## 03 · What Comp AI does

Section: `#sec-03`.

- Eyebrow: What Comp AI does
- Sentence (the section's accessible title, `aria-live="polite"`) *(JS, array `SENT`)*, one per tab, two roles each:

| Tab | Sentence |
|---|---|
| 01 Policies | **Agent** drafts from your handbook and tools. **You** approve before it goes live. |
| 02 Evidence | **Agent** collects and timestamps the proof. **You** fix only what is flagged. |
| 03 Vendors | **Agent** reads reports, chases the gaps. **Expert** makes the final call. |
| 04 Risk | **Agent** scores and ranks on the live picture. **Expert** reviews the high risks. |
| 05 Proof | **Agent** keeps every control current. **You** show it to the auditor. |

- Tabs (`role="tablist"`): **01 Policies** · **02 Evidence** · **03 Vendors** · **04 Risk** · **05 Proof**

**What is visible per tab:** the print (canvas), and on the side the **lead** and the **More** paragraph, plus the
“Connected to your stack” logos. Everything else in the panel is **in the markup but hidden** (`display: none !important`,
“the client shows no product for now”): the figure, the product window, the pins, the floating card, the “In the app”
label and the numbered points. It is listed below, marked *(hidden)*, so the copy is not lost if the product UI comes back.
Copy per tab:

### 01 Policies

- *(hidden)* Figure: **18** — policies drafted from how your company runs
- *(hidden)* Window: header **Policies** · 4 of 18 shown · status line “Agent · drafting from your org context” **Live**
  - List: Access control **Ready** · Incident response **Drafting** · Data retention **Ready** · Vendor management **Needs you**
  - Document: **Access control policy** — Access to systems is granted on the principle of least privilege and reviewed every quarter. / New accounts are approved by the system owner before they are created.
  - Written from: Okta · Employee handbook · Your org context
  - Footer: Version 3 · 4 min ago · **Ready for review**
- *(hidden)* Floating card: Approval request · **Marco D.** · Vendor management policy is ready. Approve to publish it. · **[Approve]** · Drafted by agent · 4 min ago
  - After click *(JS, `DONE.approve`)*: button “Approved”, text “Approved. The policy is now published.”, foot “Approved by you · just now”; list row → **Published**; status line → “Agent · vendor management policy published”
- Side: label **In the app · Policies** *(hidden)*
  - Lead: Agents draft and update policies from how your company actually runs.
  - More: The agent picks the policies your frameworks call for and drafts each one from your handbook, your tools and how your team really works, in your language rather than a template. Every line links back to where it came from, and nothing goes live until you approve it.
  - *(hidden)* Points: 1 Picks the policies you need · 2 Drafts in your language, not a template · 3 Every line shows where it came from
  - Connected to your stack: six tool logos

### 02 Evidence

- *(hidden)* Figure: **1,284** — evidence items collected, 94% of controls covered
- *(hidden)* Window: **Evidence** · Last 24 hours · “Agent · collecting evidence from connected tools” **Live**
  - Figures: **1,284** Items collected · **6** Connected tools · **94%** Controls covered
  - Rows: Okta — MFA is enforced for all users **Collected** · GitHub — Branch protection is on for main **Collected** · AWS — Backups enabled, restores tested **Collected** · Google Workspace — Offboarding done within 24 hours **Collecting**
  - Footer: Collected by agent from 6 connected tools
- *(hidden)* Floating card: New evidence · **GitHub** · 12 items collected and timestamped. Branch protection confirmed for main. · Just now · stored with the audit trail
- Side: label **In the app · Evidence** *(hidden)*
  - Lead: Proof comes straight from the tools you already use, continuously.
  - More: Agents connect to the tools you already use and pull the proof straight from them, timestamped, around the clock. Coverage updates as evidence comes in, and gaps are flagged to you long before an auditor could find them.
  - *(hidden)* Points: 1 Proof pulled straight from your tools · 2 Coverage updates as it collects · 3 Gaps are flagged before the auditor finds them

### 03 Vendors

- *(hidden)* Figure: **3 of 4** — checks passed on a new vendor
- *(hidden)* Window: **Vendors** · New vendor · “Agent · reviewing against your requirements” **Live**
  - Vendor: **Northwind Analytics**
  - Figures: **3 of 4** Checks passed · **7** Documents read · **0** Waiting on vendor
  - Rows: SOC 2 report is on file **Verified** · Data processing agreement is signed **Verified** · Subprocessors are listed **Verified** · Penetration test summary **To request**
  - Footer: Low risk · Expert review requested
- *(hidden)* Floating card: Email draft · to Northwind Analytics · **security@northwind.example** · Hi, we are reviewing Northwind as a vendor. Could you share your latest penetration test summary? · **[Send]** **[Edit]** · Drafted by agent · sends after your OK
  - After Send *(JS, `DONE.send`)*: “Sent”, “Sent. The agent will check back and attach the summary.”, “Sent by you · just now”; last row → **Requested**; Waiting on vendor → **1**; status line → “Agent · request sent, waiting for the vendor”
- Side: label **In the app · Vendors** *(hidden)*
  - Lead: A new vendor shouldn't mean a new research project.
  - More: When a new vendor comes in, the agent reads their security reports and agreements, checks them against your requirements and chases whatever is missing. An expert reviews the result and makes the final call before the vendor gets access.
  - *(hidden)* Points: 1 Reads reports and agreements for you · 2 Chases what is missing · 3 An expert makes the final call

### 04 Risk

- *(hidden)* Figure: **5 × 5** — likelihood × impact, re-ranked as your systems change
- *(hidden)* Window: **Risk** · Live register · “Agent · assessing risk on the live picture” **Live**
  - Heat map label: Likelihood × impact
  - Rows: R-04 Access not reviewed quarterly **High** · R-07 Vendor has no recent SOC 2 **Medium** · R-11 Laptops without disk encryption **Medium** · R-02 Unpatched dependencies **Low**
  - Footer: Reassessed when your systems change · Expert reviews high risks
- *(hidden)* Floating card: Expert review · **R-04 · Production access** · Assigned to a Comp AI expert. You will see the decision here. · Requested by agent · High risk
- Side: label **In the app · Risk** *(hidden)*
  - Lead: Risk is assessed on the live picture. Experts review what needs a person.
  - More: Risks are scored and ranked on the live state of your systems, not a yearly spreadsheet, and reassessed when something changes. Every risk has an owner and a status, and the high ones go to an expert for review.
  - *(hidden)* Points: 1 Ranked on the live picture · 2 Every risk has an owner and a status · 3 Experts review the high ones

### 05 Proof

- *(hidden)* Figure: **94** — controls proven, each with its evidence
- *(hidden)* Window: **Frameworks** · Acme · audit window Jan 12 to Feb 28 · “Agent · 94 controls proven, 6 need a person” **Live**
  - **SOC 2 Type II** · 94 of 100 controls proven
  - Figures: **94** Controls proven · **1,284** Evidence items · **6** Need you
  - Rows: CC6.1 Access limited to authorised users **Proven** · CC7.3 Incidents are evaluated and handled **Collecting** · A1.2 Backups and restores are tested **Needs you**
- *(hidden)* Floating card: Audit pack · **SOC 2 Type II** · 94 controls with evidence attached. Ready to share with your auditor. · Updated automatically
- Side: label **In the app · Proof** *(hidden)*
  - Lead: See what's getting done, not just what's due.
  - More: Every control carries its evidence, its owner and its status, so progress is something you can show at a glance. What needs a person is surfaced, never hidden, and the whole picture is ready when the auditor asks.
  - *(hidden)* Points: 1 Every control has its evidence attached · 2 Progress you can show at a glance · 3 What needs a person is never hidden

Status chip vocabulary used in the (hidden) windows: Ready, Drafting, Needs you, Published, Collected, Collecting, Verified,
To request, Requested, High, Medium, Low, Proven, Live.

---

## 04 · The people

Section: `#sec-04` (light ground).

- Eyebrow: The people
- `h2`: **An extension of your team.**
- Lead: Compliance experts who know your company, in your own Slack channel. They reach out before you ask and answer within minutes.
- Chat view switch (`aria-label="Chat view"`): **Real conversation** · **Response time**

### Card on the print *(JS, array `THREAD`, sample)*

One card per channel: topic, one line, state while running → state when done. A second small card reads “Answered in 2 min”.

| Channel | Title | Line | Running → done |
|---|---|---|---|
| # access-reviews | Q3 access reviews | Stale accounts flagged, contractor access checked, removal tickets open. | In progress → Ready for the audit |
| # audit-prep | Change-management evidence | 14 pull requests collected; the one hotfix without a review explained and attached. | In progress → Evidence complete |
| # vendors | New HR tool | A DPA drafted from your template and sent to their security contact. | In progress → Waiting on the vendor |
| Direct | Your audit on Monday | Sub-processor list chased, your Friday kept, the evidence checked twice. | In progress → On track |

### Chat window (`role="log"`, aria-label “Sample conversation with a compliance expert”) *(JS, array `CONV`, sample)*

- Rail: **Comp AI** · Channels: # access-reviews, # audit-prep, # vendors · Direct: Compliance expert
- Header: **Compliance expert** · subtitle per channel · status **Online**
- Composer placeholder: Message Compliance expert
- Sender names: **Compliance expert** (tag *Expert*) and **You**

**# access-reviews** — SOC 2 · Access reviews

- Expert 09:02: Your auditor asked for Q3 access reviews. I pulled them from Okta and flagged two stale accounts. Want me to open the removal tickets?
- You 09:03: Yes. Can you check contractors too?
- Expert 09:06: Done. Three contractor accounts were inactive. Tickets are open and I'll confirm when they close. — *Replied in 3 min*
- You 09:11: Does this affect the audit window?
- Expert 09:13: No. The window opens Monday and the evidence is already in. I'll flag anything that changes before then. — *Replied in 2 min*

**# audit-prep** — SOC 2 · Audit prep

- Expert 14:20: Your auditor wants the change-management evidence by Friday. I collected 14 pull requests with approvals. One was merged without a review.
- You 14:22: Which one? I can explain it.
- Expert 14:23: PR #482 from Tuesday. If it was a hotfix, add one line of context and I'll attach it to the evidence. — *Replied in 1 min*
- You 14:25: It was a hotfix for the login bug. Added the note.
- Expert 14:27: Got it. The evidence is complete and in the audit folder. — *Replied in 2 min*

**# vendors** — SOC 2 · Vendor management

- Expert 10:40: Your new HR tool handles employee data but has no DPA on file. I drafted one from your template. Want me to send it to their security contact?
- You 10:44: Yes, please.
- Expert 10:46: Sent. I'll review their answer and tell you if anything needs your sign-off. — *Replied in 2 min*
- You 10:52: Does this block onboarding?
- Expert 10:54: No. You can onboard them now. The DPA is only needed before real employee data goes in. — *Replied in 2 min*

**Direct** — Direct message

- Expert 08:40: Heads-up: the vendor you added yesterday hasn't shared its sub-processor list. I've asked for it.
- You 08:52: Thanks. Can this wait until Friday?
- Expert 08:53: Of course. I'll keep it and remind you on Thursday. — *Replied in 1 min*
- You 09:10: Is the audit still on for Monday?
- Expert 09:12: Yes. I went through the evidence twice, and it's all there. — *Replied in 2 min*

The first conversation is also in the HTML, so the section reads without the script.

---

## 05 · Who it's for

Section: `#sec-05` (light ground).

- Eyebrow: Who it's for
- `h2`: **Ready now. Ready as you grow.**
- Lead: Wherever you start, the work you've already done carries into the next framework.
- Steps (ordered list):
  1. **Startups** — **Founders** get compliance-ready faster and close deals sooner.
  2. **Mid-market** — **Compliance teams** save hours of manual work every quarter.
  3. **Enterprise** — **Security and GRC leads** add the next framework without starting over.
- **[Book a demo ›]** → `#demo` · **[Explore frameworks ›]** → `#frameworks` *(no element has this id yet)*

### Chart (`<figure>`)

aria-label: “Frameworks by stage. Startup: SOC 2. Mid-market: SOC 2 reused, ISO 27001 and HIPAA new. Enterprise: SOC 2, ISO 27001 and HIPAA reused, GDPR, ISO 42001 and PCI DSS new.”

| Column | Frameworks | Figure |
|---|---|---|
| 01 Startups · Founders | SOC 2 (new) | **6** days — to audit-ready — Persona AI · SOC 2 |
| 02 Mid-market · Compliance teams | SOC 2 (reused), ISO 27001 (new), HIPAA (new) | **120** hours — of employee time saved — RiskInMind · SOC 2 |
| 03 Enterprise · Security and GRC leads | SOC 2, ISO 27001, HIPAA (reused); GDPR, ISO 42001, PCI DSS (new); **Next framework** *Try it* | **5** weeks — to SOC 2 + HIPAA audit-ready — Anodes AI · two frameworks |

- Legend / filter (`aria-label="Show frameworks"`): **Reused** · **New at this stage**
- “Next framework” button (aria-label “Add the next framework”) adds, in turn *(JS, array `NEXT`)*: NIST CSF, NIS2, DORA, ISO 27701, CCPA, SOC 2 Type II

### Story cards *(JS, array `STORIES`)*

Quotes in quotation marks are verbatim from trycomp.ai/case-studies; lines without them are the case study's headline.
Each card: name or logo, framework, text, one result, **Read the story ›**, and dots to page through (“More customer stories”).

Startups card:

| Customer | Framework | Text | Result | Link |
|---|---|---|---|---|
| Persona AI | SOC 2 | “Comp AI got us audit-ready in days and cleared the path for our largest enterprise contracts.” | ARR unlocked **$400K+** | `/case-studies/persona-ai` |
| Narrative AI | ISO 27001 | “We went from non-compliant to a successful pass first time with Comp AI’s help.” | Certified in **<2 weeks** | `/case-studies/narrative-ai` |
| Zernio (logo) | SOC 2 · GDPR | Audit-ready in days, then SOC 2 and GDPR compliant in three months, from a standing start. | Hours saved **~200 h** | `/case-studies/zernio` |

Mid-market card:

| Customer | Framework | Text | Result | Link |
|---|---|---|---|---|
| RiskInMind | SOC 2 | “Comp AI made it easy to get our SOC 2 certification, which was a major milestone for us.” | Customer won **$100K** | `/case-studies/riskinmind` |
| Anodes AI | SOC 2 · HIPAA | HIPAA and SOC 2 audit-ready in five weeks, to unlock pilots. | Hours saved **103 h** | `/case-studies/anodes-ai` |
| Cap (logo) | SOC 2 | Audit-ready in one month, saving roughly a month of documentation collection. | To audit-ready **1 month** | `/case-studies/cap` |

The figures differ slightly between sources (Persona AI “6 days” vs “within two weeks” in its body; Anodes AI “5 weeks” vs
“8 days” on its card). Comp AI should confirm which figure to show; see `open-questions.md`.

---

## 06 · Trust

Section: `#sec-06` (light ground).

- Eyebrow: Trust
- `h2`: **Don't trust us. Verify.**
- Lead: Security leaders have heard enough big AI claims. So don't take ours on faith: the code is open source, the evidence updates live, and our trust center is public.
- *(hidden by CSS)* **[Visit the trust center ›]** → `#trust-center` · **[View the code on GitHub ›]** → `https://github.com/trycompai/comp`. The captions below carry the same links.
- *(hidden by CSS)* Print: aria-label “A person in profile turning into interlocking circles, like a seal”
- Each caption gets a small black motif tile (the client's Blend motifs) above its label.

Three proofs. Each is a small window *(sample, interactive)* and a caption.

### 01 · Open source

- Window: **trycompai / comp** · *Try it* · star button **2.1k** (aria-label “Star the repository (2,134 stars)”)
  - Code: `agents/evidence/collect.ts` — `// every item keeps its source and time` / `await evidence.save({ control: "CC6.1", source: "okta", checkedAt: now(), })`
  - Commits (each opens its diff): Cite the source for every policy line · 2h — Add MFA check for Google Workspace · 5h — Retry when AWS rate-limits a request · 1d
  - Footer: **40** contributors · Click a commit to see the change
- `h3`: **Read the code.**
- Comp AI is open source. See how the agents collect evidence and run checks before they touch your data.
- **View on GitHub ›** → `https://github.com/trycompai/comp`

### 02 · Live evidence

- Window: **Evidence** · *Try it* · **Live**
  - MFA enforced for all users — Okta · CC6.1 — Passed · 12s
  - Branch protection on main — GitHub · CC8.1 — Passed · 1m
  - Backups encrypted at rest — AWS · A.8.13 — Passed · 3m
  - Offboarding within 24 hours — Google Workspace · CC6.2 — Needs review · 6m
  - Inactive accounts removed — Okta · CC6.3 — Passed · 9m
  - Opened row: From the {tool} API · kept with the audit trail · **[Re-run]**
  - Footer: Last sync **4s** ago · Click an item to see its source
- `h3`: **Watch the evidence.**
- Evidence comes straight from your systems and updates live. Every item shows where it came from and when it was checked.
- **See how it works ›** → `#sec-03`

### 03 · Trust center

- Window: URL **trust.trycomp.ai** · *Try it*
  - **Comp AI Trust Center** · Public · updated continuously
  - SOC 2 Type II ✓ · ISO 27001 ✓ *(placeholders until Comp AI confirms its own frameworks)*
  - Controls (each opens): Data encrypted in transit and at rest — 4 evidence items · checked 2 min ago / MFA on every employee account — 2 evidence items · checked 5 min ago / Access reviewed every quarter — Last review signed off by an expert · 12 days ago
  - Footer: **XX** controls monitored *(placeholder)* · **[Request report]**
- `h3`: **Check our trust center.**
- Our own controls, policies and reports are public. Check them before you ever talk to us.
- **Visit the trust center ›** → `#trust-center` *(placeholder)*

---

## 07 · Customer stories

Section: `#sec-07` (light ground).

- Eyebrow: Customer stories
- `h2`: **Results, not claims.**
- Lead: More than 1,000 companies run compliance on Comp AI. Here's what changed for some of them.
- **[Book a demo ›]** → `#demo` · **[All customer stories]** → `https://www.trycomp.ai/case-studies`

### Bento (`aria-label="Customer stories"`)

Featured card (Persona AI logo):

- Label: SOC 2 · Switched from Vanta
- `h3`: **Why Persona AI switched from Vanta to Comp AI.**
- Quote: “Comp AI got us audit-ready in days and cleared the path for our largest enterprise contracts.”
- Figures: ARR unlocked **$400K+** · To audit-ready **6 days** · Hours saved **85 h**
- **Read the story ›** → `https://www.trycomp.ai/case-studies/persona-ai` (screen readers hear “Read the story: Persona AI”)

Small cards (every card is a link; the hidden suffix names the customer). Not every card shows at every width:
desktop ≥ 1600 shows the featured card + Zernio, Luthor AI, RiskInMind; 1024–1599 shows featured + Zernio, Luthor AI;
below 1024 all five show (see `open-questions.md`).

| Customer | Label | `h3` | Link |
|---|---|---|---|
| Zernio (logo) | SOC 2 · GDPR | Audit-ready in days, SOC 2 and GDPR won in 3 months, ~200 hours saved. | `/case-studies/zernio` |
| Luthor AI (logo) | SOC 2 Type II | SOC 2 Type II audit-ready in 2 weeks, 120 hours saved. | `/case-studies/luthor-ai` |
| RiskInMind (icon + name) | SOC 2 | SOC 2 passed in 20 days, and a $100K first customer landed. | `/case-studies/riskinmind` |
| Anodes AI (name) | HIPAA · SOC 2 | HIPAA and SOC 2 audit-ready in 5 weeks, so the pilots could start. | `/case-studies/anodes-ai` |

All links are absolute `https://www.trycomp.ai/case-studies/...`. Note: the 07 card says Luthor AI saved 120 hours; the 05
chart gives 120 hours to RiskInMind. Check against the case studies.

### Logo row

**1,000+** companies, startup to enterprise · Dub · Corgi · Transloadit · Unkey · Inference · Better Auth ·
**All customer stories ↗** → `https://www.trycomp.ai/case-studies`

---

## 08 · Power quote

Section: `#sec-08` (light ground, its own print). The anchor `#demo` sits on this section's content wrapper, so every
“Book a demo” that points to `#demo` scrolls here.

- `h2` (`display-xl`): **See the software work / ——— before you buy it.**
- Sub: Watch Comp AI do the work on your own stack in a 20-minute call. See what sets your price, and get answers to the questions teams ask first.

## 08 · Pricing

Section: `#sec-08-price` (dark).

- Eyebrow: Pricing
- `h2`: **What sets the price**
- Lead: Pick what applies to you, or start from a company like yours. We confirm your number on a 20-minute call.

### The call, step by step (`aria-label="The 20-minute call, step by step"`)

1. **Step 1 · Min 0–5 — You show us your stack.** Your tools and the frameworks you need.
   - Tools: AWS · GitHub · Google Workspace · Okta · **More** *Try it* (aria-label “Add one more tool”)
   - “More” adds, in turn *(JS, array `EXTRA`)*: Azure (+34), Jamf (+21), Slack (+12), Jira (+16), Datadog (+19)
   - Counter: **212** controls mapped to your stack *(sample)*
2. **Step 2 · Min 5–15 — We do the work, live.** Agents collect evidence and draft policies while you watch.
   - Running task list *(JS, array `TASKS`, sample)*: Collect evidence from AWS (CC6.1) · Draft the access control policy (A.5.15) · Check MFA in Google Workspace (CC6.3) · Review a new vendor (CC9.2) · Map controls to ISO 27001 (A.5.1) · Pull GitHub branch protection (CC8.1) · Score laptop encryption risk (A.8.24)
3. **Step 3 · Min 15–20 — You leave with your number.** What audit-ready takes, and what it costs.
   - Plan bars: Connect · Evidence, policies · Audit · axis Today → Audit-ready · week **XX** *(placeholder)*

### Quote builder

- Header: Quote builder · No price list
- Form (`aria-label="What applies to you"`), four rows:
  - **01 Frameworks** *you need now* (multi-select): SOC 2 ✓, ISO 27001 ✓, HIPAA, GDPR, ISO 42001, Other
  - **02 Company size** *people in scope* (single): 1–50, 51–200 ✓, 201–1,000, 1,000+
  - **03 Systems** *to connect* (multi-select): AWS ✓, Google Cloud, Azure, GitHub ✓, Google Workspace ✓, Okta, Other
  - **04 Audit** (single): With Comp AI ✓, Own auditor
- Summary: “Your quote is based on” — Frameworks: SOC 2, ISO 27001 · Company: 51–200 people · Systems: AWS, GitHub, Google Workspace · Audit: With Comp AI
- Price: **Your price — Shared on the call.** We confirm the number with you in 20 minutes.
- **[Book a demo ›]** → `/book-a-demo`
- Presets (`aria-label="Start from a company like yours"`) *(JS, array `PRESETS`, placeholders to confirm)*:

| Preset | Frameworks | Size | Systems | Audit |
|---|---|---|---|---|
| Startup | SOC 2 | 1–50 | AWS, GitHub, Google Workspace | With Comp AI |
| Scale-up (default) | SOC 2, ISO 27001 | 51–200 | AWS, GitHub, Google Workspace | With Comp AI |
| Enterprise | SOC 2, ISO 27001, HIPAA, GDPR | 1,000+ | AWS, Azure, GitHub, Okta | Own auditor |

No price is calculated anywhere: the builder only collects the answers and repeats them in the summary.

## 08 · FAQ

Section: `#sec-08-faq` (dark).

- Eyebrow: FAQ
- `h2`: **Common questions**
- Lead: The answers teams ask for first. Anything else, ask it on the call.

**The call**

- **What happens in the 20-minute call?** You tell us your stack and the frameworks you need. We show Comp AI doing the work on tools like yours, live, and you leave with a plan and a price.
- **Do I need to prepare anything?** No. Bring the frameworks you need and the main tools you run on, like your cloud, code host and identity provider. That's enough to tailor the demo.
- **Who does the work, agents or people?** Agents take on the work with your company's context. Experts review the decisions that need a person. You see every step.

**Comp AI**

- **Which frameworks do you cover?** SOC 2, ISO 27001, HIPAA and GDPR, plus **XX** more. When you need the next framework, you add it without starting over.
- **How fast can we be audit-ready?** Most teams are audit-ready in **XX** weeks. It depends on where you start, and we look at that with you on the call.
- **Can our security team verify the work?** Yes. The code is open source, evidence updates live, and our trust center is public. Your security lead can check the work instead of taking our word for it.

---

## 09 · Footer

`<footer id="sec-09">`, outside `<main>`.

### Closing CTA

- `h2` (`display-xl`): **Compliance software / ——— with a work ethic.**
- Sub: AI-native compliance platform. Get SOC 2, ISO 27001, HIPAA and GDPR audit-ready faster, with more of the work handled for you.
- Form → `POST /book-a-demo`: email field (label “Work email”, visually hidden; placeholder “Work email”; `type="email"`, `required`) + **[Book a demo ›]**
- Note: A 20-minute call on your own stack. No price list, your quote on the call.

### Brand column

- Logo → `/` (aria-label “Comp AI home”)
- Our own **SOC 2**, **ISO 27001**, **HIPAA** and **GDPR** evidence is open in the Trust Center. (each framework links to `https://security.trycomp.ai`)
- G2 rating **4.7** · Read the reviews → `https://www.g2.com/products/comp-ai/reviews`
- Status: ● **All systems normal** → `https://status.trycomp.ai`

### Link columns (`<nav aria-label="Footer">`, each a `<details>` that folds on a phone)

| Product | Resources | Guides | Compare | About | Trust |
|---|---|---|---|---|---|
| How it works `/#how-it-works` | Case studies `/case-studies` | SOC 2 cost `/soc-2-cost` | Vanta pricing `/vanta-pricing` | About us `/about` | Trust Center ↗ `https://security.trycomp.ai` |
| Platform `/#product` | Compliance Hub `/hub` | SOC 2 checklist `/soc-2-checklist` | Drata pricing `/drata-pricing` | Careers `/careers` | Security `/security` |
| Book a demo `/demo` | Tools & templates `/tools` | SOC 2 for startups `/soc-2-for-startups` | Secureframe pricing `/secureframe-pricing` | Press `/press` | Responsible disclosure `/disclosure` |
| | Documentation `/docs` | SOC 1 vs SOC 2 `/soc-1-vs-soc-2` | Drata vs Vanta `/drata-vs-vanta` | Partnerships `/partnerships` | System status ↗ `https://status.trycomp.ai` |
| | GitHub ↗ `https://github.com/trycompai/comp` | ISO 42001 `/iso-42001` | Vanta competitors `/vanta-competitors` | | |
| | | GRC automation `/grc-automation` | Drata competitors `/drata-competitors` | | |

External links (↗) open in a new tab with `rel="noopener"`.

### Bottom bar

- © 2026 Bubba AI, Inc. d/b/a Comp AI. All rights reserved.
- Legal (`<nav aria-label="Legal">`): Legal overview `/legal` · Terms `/legal/terms-of-service` · Privacy `/legal/privacy-policy` · Cookies `/legal/cookie-policy` · DPA `/legal/dpa` · SLA `/legal/sla` · Subprocessors `/legal/subprocessors`
- **View as agent** → `/llms.txt` (the page in plain text for AI agents)
- Social (`aria-label="Comp AI elsewhere"`): GitHub `https://github.com/trycompai/comp` · LinkedIn `https://www.linkedin.com/company/trycompai` · X `https://x.com/compai` · YouTube `https://www.youtube.com/@trycompai`

---

## Prototype-only UI (not content)

- **UI switch** bottom-left: “UI” **Sharp** / **Rounded** (aria-label “Interface version”). For the client's comparison only;
  remove before launch. See `styleguide.md`.
