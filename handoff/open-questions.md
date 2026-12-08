# Open questions and known issues

What is not finished, what Comp AI still has to decide or supply, and what a developer should know before building.
Grouped by who has to act. Status as of 07.12.2026 (page as of commit 13e8d4c; unchanged since).

## 1. Decisions for Comp AI

| # | Question | Where | Notes |
|---|---|---|---|
| D1 | **Sharp or Rounded corners?** | Whole page | Sharp is the current design. Rounded changes only corners (14 px panels, pill buttons). Ship one and remove the switch. |
| D2 | Final list and names of the product modules | Mega menu → Product | Policies, Evidence, Vendor risk, Risk assessment, Security questionnaires, Trust Center, Audits, Pentests, Integrations, Device agent, Expert support, For Agents are working names. |
| D3 | Full list of supported frameworks | Mega menu → Frameworks (“Framework name” ×2), FAQ (“plus XX more”), 05 chart path per stage | The framework path per stage in 05 is an example. |
| D4 | Which figure to show where sources disagree | 05, 07 | Persona AI: “6 days” (card) vs “within two weeks” (body of the case study). Anodes AI: “5 weeks” vs “8 days” on its card. “120 hours saved” appears for RiskInMind in 05 and for Luthor AI in 07. |
| D5 | Should Anodes AI show on desktop? | 07 | Desktop shows 4 cards (≥ 1600) or 3 (1024–1599), so Anodes AI (and RiskInMind below 1600) is hidden there, but all five cards show on tablet and phone. |
| D6 | Pricing factors, size bands and system list | 08 quote builder and presets | Marked placeholders. Also: should the builder's picks be passed on to the demo booking (for example as query parameters)? |
| D7 | Product UI in 03 | 03 | Hidden for now (“the client shows no product for now”). The markup and copy are kept. Bring it back or remove it. |
| D8 | Permission to show each customer logo and quote | Hero, 05, 07 | Logos were taken from the customers' sites and the trycomp.ai marquee; quotes are verbatim from trycomp.ai/case-studies (read 23–24.11.2026). |
| D9 | A light theme? | Nav | A hidden dark/light toggle exists in the markup; no light theme was designed. Recommended: remove the toggle. |

## 2. Content Comp AI must supply

| Item | Where | Today |
|---|---|---|
| “XX” values | FAQ (frameworks count, weeks to audit-ready), 08 timeline (“week XX”), 06 trust-center window (“XX controls monitored”) | Literal `XX` |
| Time saved per task | 02 board (`data-saved`: 90 / 85 / 70 / 60 / 80 %) | Working values |
| Controls mapped and per-tool counts | 08 step 1 (212; Azure +34, Jamf +21, Slack +12, Jira +16, Datadog +19) | Sample |
| Comp AI's own frameworks | 06 trust-center window (SOC 2 Type II, ISO 27001) | Placeholders |
| Customer photo and a second story | Mega menu → Customers featured card | “Customer photo”, “Result from the story (placeholder)” |
| G2 rating | Hero, footer | 4.7, hard-coded; meant to come from the CMS |
| GitHub stars / contributors | 06 repository window | 2.1k / 2,134 / 40, as of 26.11.2026; consider fetching live or dropping the numbers |
| System status | Footer | “All systems normal” is static; wire it to status.trycomp.ai or remove the claim |
| Sample data in the mock-ups | 04 chat and cards, 06 windows, 08 task list | Fine as illustration; Comp AI to approve the wording |
| Production `<title>` | `<head>` | “Comp AI homepage” |

## 3. Links to wire

- **46 `href="#"`** placeholders: logo, announcement “Read the news”, Sign in, Pricing, nearly every mega-menu and sheet
  link, mega-menu featured cards.
- In-page anchors with no target: **`#product`** (hero “See the product”), **`#frameworks`** (05 “Explore frameworks”),
  **`#trust-center`** (06, twice). Decide where each goes (likely other pages).
- `#demo` works: it scrolls to the 08 quote. Decide whether “Book a demo” should scroll there or open the booking page.
- **Two demo URLs:** `/book-a-demo` (quote builder, footer form) and `/demo` (footer Product column). Pick one.
- Root-relative links (`/case-studies/…`, `/legal/…`, `/soc-2-cost`, …, 37 in all) assume the production domain. The 05
  story links are root-relative while 07 uses absolute `https://www.trycomp.ai/case-studies/…`; make them consistent.
- `og:image` is relative (`assets/img/share.jpg`); production needs an absolute URL.

## 4. To build in production (missing in the reference)

| Item | Notes |
|---|---|
| **Demo booking endpoint** | The footer form posts `email` to `/book-a-demo`, which does not exist (“not built yet”). Connect to the CRM / scheduler; add success and error states. |
| Email field focus | The footer input has `outline: none`; only its border changes on focus. Add a visible focus ring. |
| Menu sheet accessibility | No focus trap, page behind not `inert`, no open/close transition. |
| 03 tabs accessibility | Add `aria-controls`, `aria-labelledby`, arrow-key navigation, `hidden` on inactive panels. |
| 04 channels on phones | At ≤ 700 the channel rail is hidden, so channels change only by auto-play. Consider a compact channel picker. |
| Production fonts | Licensed Favorit Mono (the reference uses the Trial files); drop unused weights (Pro Medium, Mono Light). |
| One print engine | The fingerprint engine is copied into 8 places (hero, 03, 04, 05, 06, 07, 08, 09). Build it once as a module with shared shape data. |
| Remove prototype code | See the “Do not port” table in `sections.md`. |
| Asset weight | `index.html` is 1.1 MB, mostly inline SVG logos and shape data; move them to files or modules. |

## 5. Known issues

- **iOS Safari and `display: contents`:** in 04, `display: contents` used to reorder the window on small screens blanked
  the page from 03 down in Safari on iOS. Fixed by moving the element in the DOM (Mobile 11). Rule: never use
  `display: contents`. Two rules still use it in the reference: `:is(#sec-04, #sec-05) .sw-l li` (all widths, l.2553) and
  the full-width heads of 02, 03, 06 and 07 at ≥ 1024 (l.2159), whose inner `div` is flattened into the 12-column head grid. No bug seen, but test on a real iPhone and on iPad in landscape, or replace them.
- **Blur on iOS:** CSS `filter: blur()` in reveals stutters on iOS Safari, so reveals have no blur below 1024.
- **Slow first canvas frames on phones:** the hero UI waits for 3 drawn frames (1.5 s fallback) before it enters.
- **Hidden code still running:** the 05 background head and the 06 background print are hidden by CSS but their scripts
  still draw. Remove them.
- **Rounded after resize:** the Rounded choice is applied at load only on ≥ 1024; resizing up from a small window does not
  apply it until reload (moot once D1 is decided).
- **Reduced motion is read once** at load; changing the OS setting needs a reload.
- `file://` does not work: the trust motifs in 06 are fetched, so the page must be served over HTTP.

## 6. Process

- `styleguide/typography.md` and `styleguide/layout.md` are v0.2 and marked work in progress. Nothing has been turned into
  tokens or components yet. `tokens/comp-ai-colours.css` is the brand library and is not linked by the page.
- Responsive was checked from 1440 up on desktop, around 900 on tablet and at 390 / 320 on phone. 1024–1439 must not break
  but was not reviewed in detail.
- Not decided in this repo: the production stack and CMS (the current-site map assumes the Sanity page builder), where
  the production code lives, who reviews the build against this reference, and the timeline. Agree them with the
  project lead before starting.
- Client previews are deployed by hand to Vercel, one project per version, not connected to GitHub (see `HANDOFF.md` §6).
