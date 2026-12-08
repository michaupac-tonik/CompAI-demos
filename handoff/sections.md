# Sections

The contract of every part of the page: what it is made of, its states, how it moves, and how it changes on tablet and
phone. Copy is in `content.md`; breakpoints and global layout rules are in `responsive.md`; tokens in `styleguide.md`.

Line numbers (`l.1234`) point into `homepage/index.html` as of commit 13e8d4c (07.12.2026; the page has not changed since). They will drift as the file changes; search
for the class names instead when they do.

## How to read the reference code

`index.html` is a design reference, not production code. Before porting a section, know this:

- **The CSS of one element is spread over several layers**, in this order: the section's own block
  (`/* @section:NN css:start */`), the “general updates / general fixes” layers (~l.1868–2950, including “Type system v0.2”
  and “Layout system v0.1”), the **MOBILE** block (~l.2950, below 1024) and the **TABLET** block (~l.3161, 768–1023).
  Later layers win, often through `html:not(#_)` specificity. Read all layers, or measure the computed result in a browser.
- **Some comments are stale.** Several still mention coral/orange on the light sections; the rendered colours are ink,
  greys and mint → cyan. Trust the computed style.
- **Some code is hidden but still runs** (listed per section under “Do not port”). Port what is visible.
- Breakpoint names used below: **D** desktop ≥ 1024, **T** tablet 768–1023, **P** phone ≤ 767.

---

## Page-wide systems

### Entrance of the first screen (`[data-ui]`)

- On load, a script tags the nav items, the announcement bar, the h1 kicker and lines, the subline, the CTAs, the G2
  rating, the logo table and the frameworks chip with `data-ui`, each with a cumulative delay `--d` (start 0.3 s, +0.12 s
  per element, +0.05 s between nav links).
- Hidden state: opacity 0, blur 7 px (nav items also scale 1.06). `html.ui-on` reveals them: opacity 0.7 s, transform 0.9 s
  `cubic-bezier(.16,1,.3,1)`, filter 0.8 s. The announcement bar and the chip unroll with a clip-path wipe instead.
- **Gate:** the UI waits until the hero canvas has drawn 3 frames (1.5 s fallback), so the type never lands before the
  print on a slow phone.
- On the first scroll, `html.ui-done` removes these transitions so the scroll can drive the hero's exit. The nav gets its
  own transitions back explicitly; keep that, or the compact-nav animation breaks.

### Reveal on scroll (`.rv`)

- Every section below the hero reveals its parts as they come into view: opacity 0 → 1, blur 7 px → 0, translateY 14 px → 0,
  delay `--d × 0.12 s` (plus 0.15 s on the power quotes). An IntersectionObserver with `rootMargin: 0 0 -10% 0` adds `.in`
  once, then stops observing.
- **Below 1024:** no blur (it stutters on iOS Safari), 0.5 s, `--d × 0.06 s`. A small script patches
  `IntersectionObserver` so any single threshold is capped at 0.12 and any negative bottom margin at −4 %, so blocks
  taller than the screen still fire (l.3342). In production, set these values per breakpoint instead of patching the API.

### Fade-out at the top (desktop only)

As a block leaves under the nav, it fades (opacity 1 → 0), blurs to 6 px and rises 18 px, over the last 12 % of the
viewport above the nav. Applies to 02–08 (list `SECS`, l.7225), not the hero (own exit) or the footer. Large blocks are split
into their children. **Off below 1024.** Under reduced motion only the opacity fades.

### Nav states

| Class on `<html>` | When | Effect |
|---|---|---|
| `scrolled` | scrollY > 8 | Dark translucent bar behind the nav (`rgba(0,0,0,.72)` + blur 12) |
| `nav-compact` | on above 24 px of scroll, off below 4 px | Nav row 74 → 44 px, logo scales 0.8, nav buttons 28 px; 0.55 s `cubic-bezier(.65,0,.35,1)` |
| `nav-light` | nav's midline is over 04, 05, 06, 07 or the 08 quote | Light bar `rgba(252,252,252,.86)`, ink text, ink logo, ink buttons, ink focus |
| `mega-on` | mega menu open | Solid `#0C0C0C` bar (light variant over light sections), scrim over the page |
| `sheet-open` | phone/tablet menu open | Page scroll locked, `nav-light` suspended |
| `bar-closed` | announcement closed | `--bar` animates to 0; remembered for the visit in `sessionStorage['compai-bar-closed']` |

The header also slides up by the announcement bar's height over the first ~22 % of the hero's scroll.

### Reduced motion

Honoured everywhere, section by section (there is no single switch). With `prefers-reduced-motion: reduce`: reveals are
instant, canvases draw one still frame, auto-advancing things (03 tabs, 04 chat, 05 stories, 06 live loops, 08 task list)
stay still, counters show their final value, accordions open without height animation. The setting is read once at load.

### Height animation below 1024

`<details>` elements (menu sheet groups, FAQ, footer columns, quote-builder rows) and 06's expandable rows animate their
height with a small FLIP helper (`window.flipH`, 380 ms `cubic-bezier(.2,.7,.1,1)`, content fades and rises 6 px). On desktop
the FAQ uses native `::details-content` + `interpolate-size` where supported.

---

## Announcement bar

- Full-width mint → cyan gradient bar above the nav, 40 px (32 px on P). A soft white sheen drifts across it every 4 s
  (off under reduced motion).
- Link: tag + text + “Read the news” + chevron. Hover: the text underline wipes in from the left; the chevron moves 2 px.
- Close (×): rotates 90° and scales on hover; 40 × 40 hit area on touch. Closing animates the bar away and is remembered for
  the session.
- ≤ 600: the short text, no “Read the news”.

## Navigation

- Fixed, z-index 30. Logo left, links centred, actions right.
- Links: `#C9C9C9` at rest; hover/focus white with a 1 px underline wiping in from the left. Dropdown triggers are
  `<button>` with `aria-expanded` / `aria-controls`; the chevron turns 180° when open.
- **≥ 1280:** links + mega menu. **Below 1280:** links hidden, a **Menu** button opens the sheet (this includes desktop
  1024–1279). Below 1024 the button is an icon (two bars that turn into an ×).
- P: “Book a demo” leaves the bar (it is in the sheet); ≤ 600 “Sign in” leaves the bar too.

### Mega menu (≥ 1280)

- Full-width black panel under the nav, columns on the page grid plus a featured card on the right (`--cols` 3 or 2).
- Opens on hover for a fine pointer, or on click. Stays open while the pointer is over a tab or the panel; closes 200 ms
  after it leaves, on Esc (focus returns to the tab), on a click outside, or after 40 px of scroll. ArrowDown on a tab opens
  it and focuses the first link.
- Switching tabs slides the content ±28 px from the side of the new tab; the panel height eases to fit (0.38 s).
- The page behind is dimmed (50 % black) and blurred 6 px.
- Item hover: 5 % white backdrop; the icon's border and stroke turn mint.

### Menu sheet (< 1280)

- Full-screen black sheet under the nav bar (the × stays usable). Built by script from the mega menu's markup: each menu
  becomes a `<details>` group (60 px summary, `title-m` Light) listing the column heads (`label-s`) and item titles
  (`body-m`, 44 px rows). One group open at a time. Pricing is a plain link. Sign in + Book a demo at the foot, 48 px.
- Closes on any link, Esc (focus back to the button) or resize to ≥ 1280.
- **To add in production:** a focus trap and `inert` on the page behind; an open/close transition (today it just shows).

---

## Hero

**Structure:** `section.hero` with a fixed `canvas#print`, then `.hero-inner` (text block + logo table). The text block
holds the h1 (kicker + two lines), subline, CTA row (primary, secondary, G2 rating) and the frameworks chip. The logo table
is an 8-column grid: a lead cell, 14 logo cells, a story link cell and an “All customer stories” cell.

### The fingerprint print (`#print`)

- **2D canvas**, `position: fixed; inset: 0`, behind everything. Drawn from `window.BLEND_FIELDS`
  (`assets/js/shapes-phase.js`): a 45° diamond lattice (1480 × 1891, 28 px pitch) and three fingerprint shapes (6d, 7b, 8b),
  each with per-point ridge phase, width and mask.
- Every frame: fill black, build the diamonds into `Path2D`s bucketed by colour, fill and stroke each bucket. Diamonds never
  touch (a neighbour rule).
- **Colour:** `#24FF63` at the top of the screen to `#00FFEE` at the bottom. Under a press, lines warm towards
  `rgb(241,188,55)` then `rgb(245,56,14)` (the heat map); the far side dims up to 48 %.
- **Entrance “press”:** the print is pressed in from black over 3.5 s, a front growing from the core along the print's
  own ridge lines.
- **Cursor press (mouse/pen):** lines thicken, densify and sharpen within a radius around the cursor, dots are pulled
  towards it, a short trail follows. Entering the core of the shape **morphs** it to the next shape (6d → 7b → 8b) as a wave
  from the cursor (at least 1.4 s between morphs). After 3 s at rest the press lets go and the print returns to shape 1.
- **Touch:** a tap on the hero (not on a link or button) presses at that point and sends a morph wave from it.
- **Ambient:** after 2.6 s without a pointer, a soft press loops slowly around the print and the gradient drifts.
- **Placement:** desktop scale 0.8 at 1280 → 1.2 at 1920 (capped by the viewport height), core at 74 % x / 44 % y;
  601–1023 core at 70 % / 30 %; ≤ 600 core at 62 % / 20 %. DPR capped at 2.
- **Scroll exit:** as the hero scrolls away, the squares shrink into a fine “mist” (canvas opacity falls to 0.32). Over
  the mist, the cursor makes nearby dots grow. When 02 reaches its third stage (Comp AI) the mist rises to 0.5. As 03 comes
  in, the dots vanish one by one, bottom up (`window.printOut`), and the canvas is hidden.
- **Performance:** the rAF loop sleeps when nothing moves, when the canvas is off screen and when the tab is hidden. All
  CPU-side 2D; a WebGL port is possible but not required.
- **Fallback:** without the data the hero is plain black with the type. Reduced motion: one still frame, no press.

### Hero UI exit on scroll

The text leaves in reverse order (chip → G2 → buttons → subline → h1 lines → kicker): each fades, blurs up to 8 px and
rises 22 px, staggered. On desktop the logo table fades and blurs as its top moves from 45 % to 10 % of the viewport.

### Hero per breakpoint

- **D:** text bottom-left over the print (max `min(760px, 46%)`), the logo table as the last row 24 px above the fold;
  CTA row does not wrap; G2 rating beside the buttons behind a hairline.
- **T:** text pinned to the foot of the first screen (max 640 px); G2 beside the buttons; the logo table below the fold,
  5 columns with the lead cell across the top.
- **P:** text at the foot of the first screen; the two CTAs side by side, equal width, 48 px; G2 on its own row under them;
  logo table 3 columns, 64 px rows, logos at 0.8×.

---

## 02 · The shift (`#shift`)

**Structure:** head (eyebrow, h2 with a dimmed second half `.now`, lead), a 3-button stage switch, an ordered list of three
stages (each focusable, `role="button"`), and the board (`role="table"`): a head row, five task rows, a foot row.

**States:** `section[data-stage="0|1|2"]`; the active stage `li.on`; each row `data-s` 0–2. At stage 2 (Comp AI):

- the second half of the h2 lights up;
- each row's owner cross-fades from “Your team” to “Comp AI agent” (+ “Expert review”);
- a mint → cyan **time-saved bar** grows in from the right (clip-path 0.9 s), its length = `data-saved` % of a track that is
  the right 62 % of the row; the “Time saved” legend appears;
- the tool line swaps “a spreadsheet” → “a dashboard” → “Comp AI” with a blur-out (170 ms) / blur-in (420 ms).

**Interaction:** **no scroll pin**. The stage follows the section's position: progress
`p = clamp((vh − top) / (vh/2 + h/2))`, stages at 0.2 / 0.55 / 0.9. The rail between the stages fills with the mint → cyan
gradient, eased. Rows change one by one inside each step. **A click on a stage or the switch takes over for good** (the
section stops following the scroll). Entrance: eyebrow → h2 → lead → steps → rows, from 0.3 s, 0.12 s apart.

**Exit (D only):** the section's sticky content fades out as 03 rises.

**Per breakpoint:**

- **D:** h2 on columns 1–7, switch on 8–12; steps on 1–5, board on 6/7–12. Board rows in `body-m` from 1280.
- **T:** one column; 96 top/bottom, 40 to the switch and steps, 48 to the board; stage names in `title-m` Light.
- **P:** one column; every stage keeps its description visible.

Reduced motion: shows stage 3 at once, everything filled.

---

## 03 · Power quote (`.quote-03`)

`display-xl` heading in two lines; the second line starts with a horizontal rule (`.q-rule`) at x-height that makes the line
end flush with the first. Sub in `lead-l`. Reveal line by line. Below 1024 the lines may wrap and the rule is a fixed 1.4 em;
padding 96 / 56 on P and T. The same pattern is used by the 08 quote and the 09 CTA.

## 03 · What Comp AI does (`#sec-03`)

**Structure:** eyebrow; a **sentence bar** (the section's title, `aria-live="polite"`) with two roles (“Agent”, “You” /
“Expert”); a tab list of five tabs (number + name); a stage with five panels. Visible in each panel: the **key visual**
(canvas) and the side column (lead, paragraph, “Connected to your stack” logos). The product UI, figure, pins and floating
cards are hidden (see `content.md`).

**Tabs:**

- `set(i)` toggles `.on` / `aria-selected` and swaps the sentence: the words leave last-first, the roles retract, then the
  new sentence builds in word by word. The bar's height is locked to the tallest sentence, so nothing below moves.
- **Auto-advance** every 7 s, shown as a progress bar on the open tab. Only at ≥ 1101 px, while the section is ≥ 45 % in view,
  after the entrance, and until the visitor clicks a tab (then it stops for good). Hover or focus pauses it.
- Entrance choreography: tabs +120 ms → sentence +400 ms → stage wipe +760 ms → foot +1300 ms.
- **To add in production:** `aria-controls` / `aria-labelledby`, arrow-key navigation, and `hidden` on inactive panels.

**Key visual:** one 2D canvas that moves into the open tab. It resamples the hero's print data on an 11 px diamond pitch,
rotated 25°, in 14 bands mint → cyan; the top 24 % fades out along a wobbly arc. A tab change morphs it to another shape as a
wave starting under the selected tab. Hover presses and morphs it like the hero; after 3 s at rest it returns. Below 1024 it
grows in as a wave from the top when 30 % of it is in view.

**Per breakpoint:**

- **≥ 1101:** visual left, side column right.
- **≤ 1100:** the tab row becomes a **sticky horizontal scroller** under the nav (`rgba(0,0,0,.94)`); no auto-advance.
- **T 800–1023:** side by side again: visual 7/12 (square) left, text 5/12 right, logos at the column's foot, 32 apart.
- **T 768–799:** one column; the visual 1:1 in its box, fading at its foot; the text 40 below.
- **P:** square visual masked to transparent at its foot; the text rises 34 % into the faded part. The tab row fades at its
  edge and scrolls the open tab into view. The sentence is `display-l`.

---

## 04 · The people (`#sec-04`, light)

**Structure:** two columns: the **window** (`.art-04`, black, a print of a head in profile drawn on a canvas, with a
notification card and a “reply time” chip floating on it) and the text column (eyebrow, h2, lead, a 2-button view switch,
the chat).

**Chat:** a Slack-like window: rail (workspace, three channels, one DM), header (name, subtitle, “Online”), message track,
composer placeholder. Four conversations (`CONV`) play one after another:

- When shown, the expert “types” (dots, 800 ms), then the message appears; your replies follow; “Replied in N min” rows sit
  between. The newest row scrolls into view inside the chat.
- After a conversation ends, the next channel opens 4.2 s later (unread dot clears when seen). Auto-play pauses while the
  chat is less than 30 % in view or the tab is hidden. **Any click on a channel or the switch stops auto-play for good.**
- Wheel events pass through to the page when the chat is at either end, so it never traps the scroll.
- **Response time** view (switch): messages dim to 30 %, the reply-time rows come forward, the header shows the average
  reply time.

**Card on the print:** shows the current thread (`THREAD`): topic, one line, state “In progress” → done state (green square).
Swaps with a WAAPI fade (out 420 ms, in 800 ms) and drifts gently (7 s loop).

**Print:** a head in profile (shape data `PERSON` inline) on the same lattice as the hero. Grows in over ~2.8 s. Mouse/pen
press after 600 ms; moving into the head morphs it into the second head shape; returns after 3 s of rest. Touch is ignored.
Avatars in the chat are crops of the same print.

**Per breakpoint:**

- **D:** two equal columns, text left, window right; window height `clamp(560px, 84svh, 880px)`; chat up to 560 px wide
  (660 from 1600).
- **Below 1024:** one column, **head first**: eyebrow, h2, lead, then the window, then the switch and the chat. A script
  moves the window in the DOM between the lead and the switch (`matchMedia('(max-width: 1023px)')`). **Do not use
  `display: contents` for this:** it blanked the page from 03 down in Safari on iOS. Chat 440 px tall.
- **T:** window full width, 16:10.
- **P:** window square, 48 under the lead; switch 40 under the window; the card top-left and the chip bottom-right, 16 in.
- **≤ 700:** the channel rail is hidden; channels change only by auto-play (see `open-questions.md`).

Reduced motion: all rows shown at once, no auto-play, no intro, no morph.

---

## 05 · Who it's for (`#sec-05`, light)

**Structure:** text column (eyebrow, h2, lead, three numbered steps, two buttons) and a chart (`<figure>` with a full
aria-label): three columns of framework blocks stacked bottom-up, a figure under each, story cards, an axis, and a legend
that doubles as a filter.

**Blocks:** “new at this stage” blocks have the gradient fill and a “New” tag; “reused” blocks are white with a hairline.
They stack per column on reveal (delay `--s × 0.45 s + --i × 0.08 s + 0.35 s`). The figures count up (1.1 s, ease-out) when the
chart is 30 % in view. An idle sheen runs over the last column's new blocks every 6 s.

**Legend filter:** **Reused** / **New at this stage** (`aria-pressed`): the other kind folds away, staggered 80 ms per block.

**Next framework (easter egg):** the button in the Enterprise column drops in the next framework from `NEXT`, with a
14-pixel burst and a pulse through the reused blocks of that stage. Its aria-label updates.

**Story cards (variant D, approved 25.11):**

- Two cards (Startups, Mid-market), each cycling through its stories (`STORIES`) every 7 s with a progress bar; the second
  card is offset by 2.4 s. Dots page through; a sideways swipe (> 40 px) changes the story.
- **D:** cards are folded; hovering a column, its axis label or its step heading (140 ms intent) unfolds that stage's card
  (open 560 ms, fold 420 ms, grows upwards). A click pins it. Space is reserved above the bars so opening never moves the
  layout. Hovering the Enterprise heading triggers Next framework.
- **Below 1024:** each card is moved by script into its step in the list, folded until the **Story +** button on the step's
  title line is tapped; it unfolds downwards. The Enterprise step's button is **Add framework +**: it scrolls the chart to
  the centre first, then drops the framework.

**Per breakpoint:**

- **D:** 12 columns, steps on 1–5, chart on 7–12, buttons under the steps. A script aligns the bars, steps and buttons to
  a shared baseline (≥ 1024 only).
- **T and P:** one column: text, buttons, chart, 48 apart; same story-card behaviour.
- **≤ 600:** buttons full width; blocks 36 px tall without icons.

---

## 06 · Trust (`#sec-06`, light)

**Structure:** head (eyebrow + h2 left, lead right on desktop), then three proofs. Each proof is a caption (motif tile,
label, h3, paragraph, tertiary link) over a small white product window.

**Motif tiles:** 112 × 112 black tiles with the client's Blend motifs (`assets/img/trust/motif-N.svg`, fetched and redrawn
as dots on a canvas). On hover or focus of the proof a radial wave runs through the dots.

**Windows (all interactive, sample data):**

1. **Repository:** “Try it”, a star button (toggles, mint fill, pop animation), a code block, three commits that open their
   diff (the code block hides while a diff is open), “40 contributors”.
2. **Evidence feed:** rows that open to show their source and a **Re-run** button (“Checking” spinner → “Passed” after
   1.2 s). A **Live** toggle pauses/resumes the feed (“Paused”).
3. **Trust center:** controls that open to show their evidence (and run a check animation), **Request report** (“Sending…”
   900 ms → “Requested ✓” → a three-step panel that hides after 7 s, with “Back to controls”).

“Try it” opens the first item of its window.

**Live loops:** one 1 s timer, only while the section is visible, the tab is shown and Live is on: new evidence every 3 s
(max 5), a new commit every 7 s (max 3), a control re-check every 2 s, the sync counter every second. Never under reduced
motion.

**Per breakpoint:**

- **D:** three columns (caption on top, window under it, as a subgrid); windows 300 px tall.
- **T:** each proof is a row: caption and tile 5/12 left, window 7/12 right, rows 72 apart. Head left-aligned.
- **P:** one column. **≤ 600:** windows auto height, the code block, timestamps and footer hints hidden.

---

## 07 · Customer stories (`#sec-07`, light)

**Structure:** head (eyebrow + h2; lead + two buttons), a bento of story cards, a logo row.

**Cards:** each has a black art panel (a canvas pattern sampled from the hero print at one of four scales, with its own
palette) and the text (logo or name, label, h3, link). The featured card adds a quote and three figures. **The whole card
is a link** (`.go-07::after { inset: 0 }`); the focus ring moves to the card. Hover/focus: the card lifts 4 px with a stronger
ring (0.6 s), the pattern starts flowing; it stops on leave. Before the canvas draws, a static dot grid shows.

**Per breakpoint:**

- **≥ 1600:** featured card on columns 1–6 over two rows; Zernio on 7–12; Luthor AI and RiskInMind 3 columns each.
  Anodes AI hidden.
- **1024–1599:** featured on 1–7; Zernio and Luthor AI stacked on 8–12. RiskInMind and Anodes AI hidden.
- **T:** all five: featured full width, the other four two by two.
- **≤ 700:** featured stacks (art 4:3); small cards full width with an 88 px art column; logos in two columns.
- Logo row: 8 columns on desktop; Inference and Better Auth drop out below 1280.

---

## 08 · Power quote (`#sec-08`, light)

- The 03 quote pattern on paper, no buttons. Holds the `#demo` anchor.
- **Print (`canvas.kv-08`)**: the hero's engine (press, morph, ambient drift, touch ripple), mint core to cyan edge at
  80 % opacity. The canvas reaches up over the end of 07. Copy has a paper-coloured halo so it reads over the print.
  - **D:** anchored right, 1.45× the canvas height, capped at the 1920 size. Comes in top-down over 1.7 s once 07's logo row
    is fully on screen.
  - **T 800–1023:** beside the quote, from the end of the longest line + 24, cut by the window's right edge; the section
    160 / 160.
  - **Below 800:** under the paragraph (90 % width on P, 75 % at 768–799); starts with the paragraph's reveal.

## 08 · Pricing (`#sec-08-price`)

**Structure:** head; then a 12-column grid: the **call timeline** (columns 1–4) and the **quote builder** (6–12), with the
**presets** under the builder on its left edge.

**Call timeline:** a vertical rail with three steps. When 60 % of it is in view, the rail fills once (2.6 s, ease-out) and
each step lights as the fill reaches it.

- Step 1: tool chips, then “212 controls mapped” counts up. **More** adds the next tool (`EXTRA`) with a 14-square burst;
  the count adds that tool's controls. The button goes when the list runs out.
- Step 2: a task list (`TASKS`): a new task starts every 3.2 s, runs 1.6 s (blinking diamond), then is struck through; three
  rows show. Runs only while visible and lit.
- Step 3: a small gantt (Connect / Evidence, policies / Audit) drawn with CSS.

**Quote builder:** surface `#202020` with a 2 px mint → cyan top edge.

- Four chip groups: Frameworks and Systems are multi-select (`aria-pressed`); Company size and Audit are radio groups
  (`role="radiogroup"`, arrow keys, roving tabindex).
- Every change rewrites the summary (“Your quote is based on”): picks joined by commas, “people” after the size,
  “None picked yet” for an empty group.
- **No price is computed.** The price block is fixed text, and the form never submits (`onsubmit="return false"`). The
  Book a demo button links to `/book-a-demo` without the selections.
- Presets fill all four groups; the pressed preset is recalculated after every manual change (none pressed if no exact
  match).
- **Below 1024:** the form becomes an **accordion**: one row open at a time (row 1 first), each closed row shows its picks;
  picking a size or audit opens the next row after 220 ms. The summary list is hidden; only the price block and button
  stay. P: presets **above** the builder. T: presets **under** it, 24 apart.

## 08 · FAQ (`#sec-08-faq`)

- Head; two columns of three `<details>` (“The call”, “Comp AI”), numbered 01–06 by a CSS counter.
- Summary row: 40 px number, question (`title-s`), 32 px plus toggle. Open: mint border and fill, the plus becomes a minus;
  the answer fades and drops 6 px.
- Below 1024: one column, the two groups 48 apart.

---

## 09 · Footer (`#sec-09`)

**Closing CTA:** the power-quote pattern (`display-xl`, rule 3.9 em), sub, email form, note. Behind it, the **“Comp AI”
wordmark** drawn by the print engine from `window.WORD_FIELDS` (`assets/js/word-fields.js`), full viewport width, 62 % of the
letters above the rule and the rest hidden under the links block. Press, morph along the letters' top edge, ambient drift,
touch ripple; the reveal starts when the CTA heading is 15 % above the bottom of the screen.

**Email form:** `POST /book-a-demo`, `type="email"`, `required`, browser validation only, no script. See
`open-questions.md` (endpoint, focus ring).

**Links block:** brand column (logo, Trust Center line, G2, status) and six link columns as `<details open>`:

- ≥ 768: every group forced open; clicks on the heads are cancelled, so they act as labels (mono caps).
- ≤ 767: accordions, closed at start, with +/− (18 px Light heads).

**Bottom bar:** copyright, legal links, View as agent, social icons (32 px).

**Per breakpoint:**

- **≥ 1280:** brand on columns 1–3, the six groups in one row on 4–12.
- **1024–1279:** groups three per row, two rows, on 4–12.
- **T:** one column, groups three across, 40 row gap; CTA line and form 480 wide; link block 56 top/bottom.
- **P:** form stacked, input and button 48 px, full width; legal links in a 3-column grid (2 below 375).

Link hover: underline scales in from the left, colour 74 % → white.

---

## Do not port (prototype-only or dead code)

| What | Where | Why |
|---|---|---|
| Sharp / Rounded switch, `?ui=`, `localStorage['compai-ui']` | `.ui-switch`, l.3335, 2859, 7640 | Client comparison tool; ship the chosen corners only |
| `?v05=a\|b\|c\|d`, variants a–c of 05 | l.3359, 2445–2532, 7417–7443 | D is approved; strip a–c |
| `?only=05\|06\|09` | l.3361 | Review tool |
| `?vis=data` (03 visual B, `.viz-data`) | l.7275 | Print (default) is approved |
| `?w09=mist`, `?h09=0` | l.6743 | Footer wordmark review modes |
| Review hooks `window.megaOpen/megaClose`, `heroIntro`, `heroIntroAt`, `heroDriftAt`, `heroAudit`, `heroPress`, `__p04` | various | Debug only |
| Theme toggle `#theme` and its script | nav | Hidden; no light theme exists |
| Agent ticker and pause button (`TASKS`, `#task`, `#pause`, `.strip`) | hero script | No markup; a no-op timer still runs |
| 03 product UI (`.scr`, `.pin`, `.co`, `.fx`, `.sdk`) and its handlers | 03 | Hidden by CSS (no product shown for now) |
| 05 background head `canvas.head-05` and its script | 05 | Hidden by CSS but still drawn |
| 06 head buttons and background print `.print-06` + script | 06 | Hidden by CSS; print still runs |
| 04 second canvas `cvB`; the `Path2D` / canvas `fill` monkey-patch | 04, l.4965, 5055 | Capture hack for the hero frame; rebuild properly |
| `#sec-08-close`, `.sec-08-close*`, `.sec-08-mod*` CSS | 08 | Empty / unmatched |
| `m-enter` class, `data-enter` attribute | l.16, 3509 | Nothing reads them |
| IntersectionObserver patch | l.3342 | Replace with per-breakpoint thresholds |
| Duplicated print engines (hero, 03, 04, 05, 06, 07, 08, 09) and duplicated `PERSON` data | — | Factor into one module with shared data |
