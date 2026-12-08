# Responsive

How the page changes with the viewport. The three named ranges come first; a number of secondary thresholds inside them
follow. Per-section detail is in `sections.md`; type sizes per range in `styleguide/typography.md`; spacing and the
phone/tablet layouts in `styleguide/layout.md`.

## The three ranges

| Range | Name | Checked at | Where in `index.html` |
|---|---|---|---|
| ≥ 1024 | desktop | 1440 and up (1920 is the reference); 1024–1439 must not break | Base styles and `(min-width: 1024px)` queries |
| 768–1023 | tablet | ~900 | TABLET block: `(min-width: 768px) and (max-width: 1023px)`, and `(min-width: 800px) and (max-width: 1023px)` |
| ≤ 767 | phone | 390 (and 320 for overflow) | MOBILE block: `(max-width: 767px)`; its `(max-width: 1023px)` rules are shared with tablet |

Rules:

- A rule for one range never reaches another. Changing tablet must not move desktop or phone.
- Phone and tablet rules are written `html:not(#_) .selector` to beat the sections' desktop rules without `!important`.
  In a rebuild with proper component CSS this trick is not needed.
- Scripts that behave differently on small screens are guarded with `matchMedia('(max-width: 1023px)')` or `innerWidth`.
  Phone behaviour runs below 1024, so the tablet shares it.
- **Never use `display: contents`** for reordering. In 04 it blanked the page from 03 down in Safari on iOS. Move elements
  in the DOM, or use grid/flex `order`. (The reference still has two `display: contents` rules: `:is(#sec-04, #sec-05) .sw-l li`
  at all widths, and the full-width section heads at ≥ 1024: `.sec-03 .head > div`, `.sec-06 .head-06 > div`,
  `.sec-07 .head-07 > div` and `.shift-grid > :first-child` (02), l.2159. They have not shown the bug, but avoid them in
  production; see `open-questions.md`.)
- No horizontal overflow from 320 px up.

## Secondary thresholds

| Width | What changes |
|---|---|
| ≥ 1680 | Bigger buttons (44 px primary/secondary, 36 px nav) and leads (22 px) |
| 1280 → 1920 | Large type roles and large spacing steps are fluid between these widths (1920 is the reference; each slides one step down by 1280) |
| ≥ 1600 / < 1600 | 07 bento: 4 cards vs 3; 04 chat 660 vs 560 wide |
| **< 1280** | **Nav links and mega menu hidden; the Menu button and sheet take over** (also on desktop 1024–1279); 07 logo row drops two logos; 06 column gap 16; footer link groups in two rows |
| ≥ 1101 / ≤ 1100 | 03: tab auto-advance only from 1101; at 1100 and below the tab row becomes a sticky horizontal scroller |
| 800–1023 | Tablet side-by-side layouts: 03 (visual 7/12 left, text 5/12 right) and the 08 quote (print beside the text). 768–799 stack as on a phone |
| ≤ 700 | 04 chat channel rail hidden; 07 small cards full width with an 88 px art column, logos in two columns |
| ≤ 600 | Side margins 16 (32 above); announcement bar short text; Sign in leaves the nav bar; 05 buttons full width; 06 windows auto height without the code block |
| ≤ 374 | Small tweaks: 02 switch gap, 07 figures, footer legal links in 2 columns |

Touch: `(pointer: coarse)` makes nav buttons 44 px and hero CTAs 48 px. Hover effects (mega menu on hover, cursor press on
the prints) only run for `(hover: hover) and (pointer: fine)` or mouse/pen pointer events; touch gets tap equivalents.

## Layout per range, page level

| | Desktop | Tablet | Phone |
|---|---|---|---|
| Side margins | 32 (content max 1856) | 32 | 16 (32 from 601) |
| Grid | 12 columns, 24 gutters | mostly one column; 12-column splits at 800+ for 03, 06 rows and the 08 quote | one column |
| Section padding | `--sp-6` 104 (64 at 1280); 04, the 08 quote, 08 pricing and the 09 CTA open with `--sp-7` 168 (104 at 1280) | 96 / 96 | 96 / 96 |
| Exceptions | — | 03 quote 96 / 56; 02 stage panel 96 / 96; 08 quote 160 / 160 from 800 | 03 quote 96 / 56; hero top = bar + nav + 40 |
| Section head | Eyebrow → h2 24, h2 → lead 24, head → content 64 | 24 / 20–24 / 48 | 12 / 20 / 48 |
| Head alignment | Left (buttons right on full-width heads) | Left | Left |
| Nav | Links + mega menu from 1280, Menu below | Menu (icon) | Menu (icon); Book a demo in the sheet |
| Announcement bar | 40 | 40 | 32 |
| Motion | Reveal with blur, fade-out at the top | Reveal without blur, 0.5 s, started on entry; no fade-out | as tablet |
| Corners | Sharp, or Rounded via the switch | Sharp only | Sharp only |

## Type per range (summary)

| Role | Desktop 1920 | Desktop 1280 | Tablet 768 → 1023 | Phone |
|---|---|---|---|---|
| `display-xl` | 68 | 53 | 46 → 53 | 40 |
| `display-l` | 53 | 42 | 36 → 42 | 34 |
| `title-m` | 33 | 26 | 24 → 26 | 24 |
| `lead-l` | 26 | 20 | 18 → 20 | 18 |
| `lead-m`, `title-s` | 20 | 20 | 18 → 20 | 18 |
| `body-m`, `button` | 16 | 16 | 16 | 16 |
| `body-s`, `eyebrow`, `label-s` | 13 | 13 | 13 | 13 |

The tablet sizes slide linearly from 768 to 1024 and meet the desktop's 1280 values, so nothing jumps at 1024.
Full detail in `styleguide/typography.md`.

## Section by section (summary)

| Section | Desktop | Tablet | Phone |
|---|---|---|---|
| Hero | Text bottom-left over the print; logo table as the last row above the fold | Text at the foot of the first screen; logos 5 columns below the fold | Text at the foot of the first screen; CTAs side by side; G2 on its own row; logos 3 columns |
| 02 | Head split; steps left, board right; scroll-driven stages | One column; stage names `title-m` | One column; every stage keeps its description |
| 03 quote | Two lines, rule | Lines may wrap, rule 1.4 em | as tablet |
| 03 | Visual left, side right; auto-advancing tabs | 800+: visual 7/12 + text 5/12; below 800 stacked; sticky scrolling tabs | Square visual fading at its foot, text rising into it; sticky scrolling tabs |
| 04 | Text left, window right | Head, then window (16:10), switch, chat | Head, window (1:1), switch, chat; no channel rail ≤ 700 |
| 05 | Steps left, chart right, hover cards | One column; story cards in the list, opened by Story + | as tablet |
| 06 | Three columns | Rows: caption 5/12, window 7/12 | One column; simpler windows ≤ 600 |
| 07 | Bento of 4 (≥ 1600) or 3 cards | All 5 cards, featured full width, others 2 × 2 | Stacked |
| 08 quote | Print right | 800+: print beside the text; below: under it | Print under the paragraph |
| 08 pricing | Timeline 1–4, builder 6–12, presets under | One column; accordion builder; presets under | Accordion builder; presets above |
| 08 FAQ | Two columns | One column | One column |
| 09 | Links in one row (≥ 1280) | Groups three across; CTA 480 wide | Accordions; form stacked, 48 px |
