# Layout v0.2

> **Work in progress (v0.2), not final.** Describes the v3 page in `main` (`homepage/index.html`): desktop, tablet and phone. Do not build tokens or components from this yet. Last updated: 07.12.2026.

Spacing and section layout of the Comp AI homepage, desktop (from 1024 px). Implemented in `homepage/index.html`
as tokens (`--sp-*` on `:root`) and the block “Layout system v0.1” at the end of the stylesheet.
The hero is outside this first pass. Tablet and phone are at the end: see Breakpoints, Phone and Tablet.

## Spacing scale

φ × 8: each step is about 1.6 × the one before (the type scale uses its square root, 1.272). All values sit on the 8 px grid.

| Token | Value |
|---|---|
| `--sp-1` | 8 |
| `--sp-2` | 16 |
| `--sp-3` | 24 |
| `--sp-4` | 40 |
| `--sp-5` | 64 |
| `--sp-6` | 104 |
| `--sp-7` | 168 |

## Page margins

32 px on each side on desktop (was 64); the content runs up to 1856 px wide, so a 1920 px screen keeps 32 px a side too.
On tablet and on phones wider than 600 the margins stay 32; at 600 and below they are 16.

## Fluid spacing

As the type: 1920 px is the reference. From 1920 down to 1280 px the large steps slide one step down the scale
(`--sp-7` 168 → 104, `--sp-6` 104 → 64, `--sp-5` 64 → 40, `--sp-4` 40 → 24); 8, 16 and 24 stay.
Below 1600 px the small customer-story cards in 07 stack: text on top, the visual as a strip at the bottom.

## Roles

| Role | Value |
|---|---|
| Section padding, top and bottom | `--sp-6` 104 |
| Eyebrow → h2 | `--sp-3` 24 |
| h2 → lead (stacked head) | `--sp-3` 24 |
| Lead → buttons | `--sp-4` 40 |
| Section head → content | `--sp-5` 64 |
| Blocks of content inside a section | `--sp-4` 40 |
| Between cards | `--sp-3` 24 |

### Inside a card or module

| Role | Value |
|---|---|
| Visual → the text under or beside it | `--sp-4` 40 |
| Card label → card title, title → text | `--sp-2` 16 |
| Text → the card's link | `--sp-3` 24 |
| Card text from the card's edge | 24 |

## Section head

The head follows the content under it. Everything is aligned left on the page's 12-column grid (24 px gutters).

- **Section head** where the content below runs the full width (02, 03, 05, 06, 07, 08): eyebrow, h2 (columns 1–7) and
  lead (columns 1–6) stacked on the left, h2 → lead 24; the buttons alone on the right (columns 9–12), on the lead's last
  baseline. Then a hairline 64 under the head (16% white on dark, 12% ink on light) and the content 40 under the line.
  In 03 the tabs are the line; in 08 each module opens with its own line.
- **Stacked head** where the section is two columns (04): eyebrow, h2, lead and buttons in the text column on the left,
  the visual on the right.

## Line breaks

Headings and leads use `text-wrap: balance` (lines of even length); running text uses `text-wrap: pretty`
(no lone last word).

## Breakpoints (07.12)

| Range | Name | Where in `index.html` |
|---|---|---|
| ≥ 1024 | desktop | Base styles and `(min-width: 1024px)` queries; everything above this line |
| 768–1023 | tablet | The TABLET block: `(min-width: 768px) and (max-width: 1023px)`, plus `(min-width: 800px) and (max-width: 1023px)` for the side-by-side layouts |
| ≤ 767 | phone | `(max-width: 767px)` queries in the MOBILE block |

- The MOBILE block's `(max-width: 1023px)` rules are shared by phone and tablet.
- A rule for one range never reaches another: changing tablet does not move desktop or phone.
- Phone and tablet rules are written `html:not(#_) .selector`. The extra specificity beats the sections' desktop rules
  without `!important`.
- Scripts that behave differently on small screens are guarded with `innerWidth` / `matchMedia`. Phone behaviour runs
  below 1024, so the tablet shares it: the 04 window order, the 05 story cards and Add framework scroll, the pricing
  accordion and the motion.
- Never use `display: contents`. In 04 it blanked the page from 03 down in Safari on iOS.

## Phone (767 and below)

- **Rhythm:** every section is 96 top and bottom. The exceptions:
  - the 03 quote is 96 / 56, because 03's body follows straight on;
  - the hero has its own top: bar + nav + 40.
- **Side margins:** 16 up to 600; from 601 to 767 they are 32, as on tablet.
- **Section head:**
  - eyebrow → heading 12;
  - heading → lead 20;
  - lead → section body 48.
- Every head is aligned left; 06 was centred before.
- **Inside sections:** blocks of content are 40 apart, for example 04's print and its tags.
- **One column throughout.** In 03 the print is square and fades out at its foot, and the text rises into the faded
  third. 04 shows its head first, then the print (square), then the switch and the chat.

## Tablet (768–1023)

- **Rhythm:** as on the phone, every section is 96 top and bottom. The exceptions:
  - the 03 quote is 96 / 56;
  - 02's stage panel is 96 / 96;
  - from 800 the 08 quote is 160 / 160, with its print beside it.
- **Side margins:** 32, as on desktop.
- **Section head:**
  - eyebrow → heading 24, as on desktop;
  - heading → lead 20–24, as each section sets it;
  - head → body 48.
  - Every head is aligned left, 06 included.
- **Inside sections:** blocks are 40 apart. 06's rows are 72 apart, and 05's list, buttons and chart are 48 apart.
- **768–799:** one column, as on a phone, with tablet sizes and margins:
  - 03's print stays in its box, 1:1, and fades at its foot;
  - 04's window is 16:10, full width.
- **From 800:** two layouts go side by side:
  - **03:** the print on the left (7 of 12, square), the text on the right (5 of 12), 32 apart, with the logos at the foot
    of the text column.
  - **08 quote:** the print beside the quote, from the end of the text + 24, cut by the window's right edge.
- **06:** each row is a caption (5 of 12) and its result (7 of 12), 32 apart.
- **Pricing:** the calculator folds into the phone's accordion. The premade presets sit under it, 24 apart.
- **FAQ:** one column of two groups.
- **09:**
  - the CTA line and the email form are 480 wide;
  - the footer link block is 56 top and bottom, with columns 40 apart and links 8 apart (links stay `body-m` 16).
- **Motion below 1024 (phone and tablet):**
  - reveals without blur, 0.5 s, 0.06 s between items;
  - they start as elements come in;
  - nothing fades out at the top.
