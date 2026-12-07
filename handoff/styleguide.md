# Styleguide

What the page is built from: colour, grounds, type, spacing, grid, corners, actions and focus.
Type and spacing have their own source files; this page points to them and adds everything they do not cover.

| Topic | Source of truth |
|---|---|
| Type roles, sizes per breakpoint, weights, line breaks, text colour | [`styleguide/typography.md`](../styleguide/typography.md) (v0.2) |
| Spacing scale, margins, section heads, breakpoints, phone and tablet layout | [`styleguide/layout.md`](../styleguide/layout.md) (v0.2) |
| Brand colour library (Figma “Comp AI - Brand Guidelines”) | [`tokens/comp-ai-colours.css`](../tokens/comp-ai-colours.css) |
| Colour in use, grounds, corners, actions, focus | this file |

Both styleguide files are marked work in progress: they describe the page as built, but nothing has been turned into a
token package or components yet. When this file and the code disagree, the code (`homepage/index.html` on `main`) wins;
please report the difference.

---

## 1. Type in one paragraph

ABC Favorit Pro (sans) and ABC Favorit Mono. **Light 300 above 16 px, Book 400 at 16 px and below.** Medium is not used.
Scale 1.272 (√φ) on 16: **13 · 16 · 20 · 26 · 33 · 53 · 68**, nothing below 13. Eleven roles (`display-xl`, `display-l`,
`title-m`, `lead-l`, `lead-m`, `title-s`, `body-m`, `body-s`, `eyebrow`, `label-s`, `button`). Large roles are fluid between
1280 and 1920 px; tablet has its own ramp (768 → 1024) and phone fixed sizes. Mono only in eyebrows, `label-s` and tertiary
actions, never in the nav or buttons. Headings, leads and paragraphs use `text-wrap: balance`. Full tables in
`styleguide/typography.md`.

In the CSS the roles are custom properties `--fs-*` on `:root` plus one rule per role (block “Type system v0.2”). Several
sections also keep local `--t-*` size tokens that point at the roles.

## 2. Spacing and grid in one paragraph

Scale φ × 8 on the 8 px grid: `--sp-1` 8 · `--sp-2` 16 · `--sp-3` 24 · `--sp-4` 40 · `--sp-5` 64 · `--sp-6` 104 · `--sp-7` 168.
The large steps are fluid between 1280 and 1920 px (each slides one step down). Desktop: 12-column grid, 24 px gutters,
32 px side margins, content up to 1856 px (`.wrap`). Sections are 104 top and bottom on desktop, 96 on tablet and phone.
Side margins: 32 down to 601 px, 16 at 600 and below. Full detail and the section-head pattern in `styleguide/layout.md`.

---

## 3. Colour

### Tokens used by the page

The page does **not** link `tokens/comp-ai-colours.css`; it defines its own tokens on `:root` with the same brand values.
In production, alias them to the brand library as below.

| Page token | Value | Brand library | Use |
|---|---|---|---|
| `--black` | `#000000` | (≈ neutral-000 `#010101`) | Dark ground |
| `--ink` | `#161616` | — (between neutral-000 and -010) | Text and small UI on light grounds |
| `--white` | `#FCFCFC` | — | Text on dark grounds |
| `--paper` | `#F8F8F8` | neutral-100 | Light ground (04–07, 08 quote) |
| `--nav` | `#C9C9C9` | ≈ neutral-080 `#CBCBCB` | Nav links at rest |
| `--mint` | `#24FF63` | green-080 (brand core) | Eyebrows on dark, focus ring, print, gradient start |
| `--cyan` | `#00FFEE` | cyan-080 (brand core) | Gradient end, print |
| `--eyebrow-light` | `#C12000` | coral-040 | Eyebrows on light grounds (5.7:1 on paper, AA) |
| (hard-coded) | `#202020` | neutral-010 | Quote-builder surface in 08 |
| (hard-coded) | `#0C0C0C` | — | Mega-menu panel |
| (hard-coded) | `#DFDFDF` | neutral-090 | Hairlines on light grounds (`--line-05/06/07`) |

Note: the `:root` block first sets `--eyebrow-light` to `#00802B` (green-040); a later rule overrides it to `#C12000`.
`#C12000` is the current value.

### Text colour: two levels

`--fg` is the ground's full-strength text colour (white on dark, ink on light). `--text-1` = 100 % of `--fg` for headings,
titles, buttons and menu item titles. `--text-2` = 72 % of `--fg` (`color-mix`) for leads, body and small text. Light sections
re-scope `--fg` to ink, so the same rules work on both grounds. Contrast: about 10:1 on black, 7:1 on paper.

### Hairlines

16 % white on dark, 12 % ink on light (section-head rules); `#DFDFDF` inside light-section cards; 8–10 % white inside dark
panels.

### The gradient

`linear-gradient(90deg, #24FF63, #00FFEE)`: the announcement bar, the primary button's hover fill, the builder's top edge,
selected markers in 08. Prints run mint at the top to cyan at the bottom.

### Rules for colour on light sections

- The mint → cyan of the buttons leads; everything else uses greys rather than forced colour.
- Red/coral is functional only (risk, “needs you”, errors) plus the eyebrows on light grounds.

### Grounds, in scroll order

| Section | Ground | Nav over it |
|---|---|---|
| Hero, 02, 03 (quote and tabs) | Black (the fixed hero print shows through) | Dark nav |
| 04, 05, 06, 07 | Paper `#F8F8F8` | Light nav (`html.nav-light`) |
| 08 power quote (`#sec-08`) | Paper, with its own print | Light nav |
| 08 pricing, 08 FAQ | Black | Dark nav |
| 09 footer | Black | Dark nav |

---

## 4. Corners: Sharp (default) and Rounded (alternative)

One token sets every corner on the page: `--ui-r`. Every other radius derives from it (`--r-sm`, `--r`, `--radius`,
`--radius-card`). Circles (`50%`) are not affected.

| | Sharp (default, current design) | Rounded (alternative for the client to compare) |
|---|---|---|
| `--ui-r` (panels, cards, windows, product UI) | 0 | 14 px |
| Small bits in 05 and 07 (`--r-sm`: tags, checkboxes) | 0 | 8 px |
| Buttons, email input, chips, presets, switches (`--r-pill`) | 0 | 999 px (pills) |
| FAQ toggles, footer social icons | square | circles |
| Diamond markers on multi-select chips | square | 4 px |

- Rounded changes **only corners**: no colour, spacing or type.
- It exists behind `html[data-ui="round"]` (block “alternative UI”, from 27.11) and a small **UI: Sharp / Rounded** switch
  fixed at the bottom left. `?ui=round` / `?ui=sharp` sets it; the choice is kept in `localStorage['compai-ui']`.
- Rounded applies on desktop (≥ 1024) only; phone and tablet are always Sharp and the switch is hidden there.
- **Decision pending** (see `open-questions.md`): the client picks one. Ship only the chosen one and remove the switch,
  the storage key and the query parameter.

---

## 5. Actions

One chevron for every action: SVG path `M5.5 3.5 10.5 8l-5 4.5`, stroke `currentColor`. No arrows (→) on actions;
↗ marks an external link (logo tables' “All customer stories”, footer external links).

| Action | Look | Text | Icon | Hover / focus |
|---|---|---|---|---|
| **Primary** button | White fill, ink text, 1 px white border | `button` (sans 16, Book) | chevron 14, gap 8 | Mint → cyan fill wipes in from the left (0.5 s); border mint; chevron moves 3 px right |
| **Secondary** button | 6 % white fill, 60 % white border, white text | `button` | none | White fill wipes in, text turns ink |
| **Quiet** button (Sign in) | Outline as secondary | `button` | none | As secondary |
| **Nav** “Book a demo” | Outline | `button` | chevron | As secondary; shrinks with the compact nav |
| **Tertiary** (text link with chevron: cards, panels, mega menu, “Read the story”) | No box | `label-s` (mono 13 caps), `--text-1` | chevron 13, lifted 1 px | Only the chevron moves 3 px: no backdrop, no colour change |
| **Text link** (footer, legal) | No box, `--text-2` | `body-m` / `body-s` | ↗ if external | Underline scales in from the left; colour to `--text-1` |

- On light grounds the buttons invert (ink fill, white text for primary; ink outline for secondary).
- Button heights: 40 px on desktop (44 from 1680 px); nav buttons 32 px, 28 px in the compact nav; on touch screens
  (`pointer: coarse`) nav buttons are 44 and hero CTAs 48. Phone: the menu sheet's buttons and the footer email form are
  48 px tall and full width.
- `:active` scales a button to 0.98.
- A whole card that is a link (07) moves its chevron when the card is hovered.
- Grid cells that are links (the logo tables) keep the cell backdrop on hover, like their neighbours.

## 6. Switches, chips and toggles

- **Segmented switch** (02 stages, 08 presets, 04 chat view, 05 legend): a row of buttons with `aria-pressed`; the pressed
  one is filled. Same component in all four places.
- **Chips** in the 08 quote builder: 34 px tall with a 7 px diamond marker. Multi-select chips use `aria-pressed`; single
  choice groups use `role="radiogroup"` / `role="radio"` / `aria-checked` with arrow-key navigation.
- **Disclosure** (FAQ, footer columns on a phone, quote builder rows below 1024): native `<details>` where possible; a plus
  that turns into a minus; the FAQ's open state has a mint border and fill.
- **Status chips** in the product mock-ups: `label-s`, colour by state (ready/passed = mint family, in progress = neutral,
  needs you / high = coral).

## 7. Focus

- Global: `:focus-visible { outline: 1.5px solid var(--mint); outline-offset: 3px }`.
- On light grounds the outline is ink; in 08 the controls use a 1 px white outline.
- Skip link “Skip to content” → `#main`, visible on focus.
- Known gap: the footer email input has `outline: none` and only changes its border on focus. Give it a visible focus ring
  in production.

## 8. Motion tokens

- Easing: `--ease: cubic-bezier(.2, .7, .1, 1)` for most transitions; `cubic-bezier(.16, 1, .3, 1)` for the entrance.
- Reveal (desktop): opacity 0 → 1, blur 7 px → 0, translateY 14 px → 0, staggered by `--d × 0.12 s`.
- Reveal (below 1024): no blur, 0.5 s, `--d × 0.06 s`, started as soon as an element comes in.
- `prefers-reduced-motion: reduce` is honoured section by section: content appears at once, canvases stay still.

Details per section in `sections.md`; page-wide systems in `sections.md` → “Page-wide systems”.
