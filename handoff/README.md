# Comp AI homepage: developer handoff

Everything a developer needs to build the new Comp AI homepage from the design reference in this repo.

The reference is one static page, `homepage/index.html`: desktop, tablet and phone, all styles and scripts inline, no build
step and no dependencies. It is a **design reference, not production code**: build the page in Comp AI's own stack and
use this file to see, measure and copy behaviour.

## Start here

Preview of this version: https://compai-homepage-v3-handoff.vercel.app (tools under `/tools/`, the current-site map under `/sitemap/`; links in `tools.md`).

1. Read [`../HANDOFF.md`](../HANDOFF.md) for the repo itself: getting the fonts, running the page, git workflow, the
   breakpoint house rules and how client previews are deployed.
2. Run the page:

```bash
python3 -m http.server 8800 --directory homepage
```

   Open http://localhost:8800/. It must be served over HTTP (it fetches some assets). Without the Favorit fonts in
   `homepage/assets/fonts/` it falls back to system fonts.
3. Read the documents below in order.

## Documents

| File | What it covers |
|---|---|
| [`content.md`](content.md) | Every piece of copy, section by section, with heading levels, buttons, links and the text that scripts insert |
| [`sections.md`](sections.md) | The contract of each section: structure, states, interactions, animation, behaviour on desktop / tablet / phone, and the code not to port |
| [`responsive.md`](responsive.md) | Breakpoints, secondary thresholds, page-level layout and type per range, a section-by-section summary |
| [`styleguide.md`](styleguide.md) | Colour, grounds, corners (Sharp / Rounded), actions, focus, motion; points to the type and layout specs |
| [`assets.md`](assets.md) | Fonts and licensing, images, the shape data behind the prints, scripts, what a production build needs |
| [`open-questions.md`](open-questions.md) | Decisions and content Comp AI still owes, links to wire, what is missing, known issues |
| [`tools.md`](tools.md) | The fingerprint (Blend) tools in `tools/` and the map of the current trycomp.ai in `sitemap/` |

Related, outside this folder:

| File | What |
|---|---|
| [`../styleguide/typography.md`](../styleguide/typography.md) | Type system v0.2: scale, roles, weights, sizes per breakpoint |
| [`../styleguide/layout.md`](../styleguide/layout.md) | Layout v0.2: spacing scale, margins, section heads, phone and tablet layouts |
| [`../tokens/comp-ai-colours.css`](../tokens/comp-ai-colours.css) | Brand colour library from the Figma brand guidelines |

## The page at a glance

Section numbers follow the design's chapters, not one number per block: 03 and 08 hold more than one block. In
`index.html` the blocks are delimited by `@section:NN` markers (`02`…`09`, plus `08-quote`, `08-price`, `08-faq` and
`08-close`, the paper-to-black transition under the quote). The nav and the hero have no marker: they come first in each
part of the file (CSS, HTML, JS).

| # | Section | Id | Ground |
|---|---|---|---|
| — | Announcement bar, navigation | `header.site-nav` | Mint → cyan bar; nav dark or light by section |
| Hero | Watch the work disappear. | `.hero` | Black, fingerprint print |
| 02 | The shift: Same standards. Different work. | `#shift` | Black |
| 03 | Power quote: Comp AI shows the work. | `.quote-03` | Black |
| 03 | What Comp AI does (five tabs) | `#sec-03` | Black |
| 04 | The people: An extension of your team. | `#sec-04` | Paper |
| 05 | Who it's for: Ready now. Ready as you grow. | `#sec-05` | Paper |
| 06 | Trust: Don't trust us. Verify. | `#sec-06` | Paper |
| 07 | Customer stories: Results, not claims. | `#sec-07` | Paper |
| 08 | Power quote: See the software work before you buy it. | `#sec-08` (holds `#demo`) | Paper, print |
| 08 | Pricing: What sets the price | `#sec-08-price` | Black |
| 08 | FAQ: Common questions | `#sec-08-faq` | Black |
| 09 | Footer: Compliance software with a work ethic. | `#sec-09` | Black, wordmark print |

## What is final and what is not

| Part | Status |
|---|---|
| Desktop layout (≥ 1024) | Final after the client round (v3), copy aligned with the Comp AI Communication & Strategy Guidelines (26.11) |
| Phone (≤ 767) | Laid out in full (“Mobile 1–24”, 07.12) |
| Tablet (768–1023) | Laid out section by section (“Tablet 1–21”, 07.12) |
| Copy | Final wording, but some values are placeholders (`XX`, sample data): see `open-questions.md` |
| Corners | **Open**: Sharp (default) or Rounded, the client decides |
| Styleguide | v0.2, work in progress: describes the built page; no token package or components yet |
| Links and the demo form | Placeholders: no endpoint, 46 `href="#"` |
| Fonts | Favorit Pro licensed by the client; Favorit Mono is a **trial** cut here |

## Versions

| Version | Where |
|---|---|
| v3 desktop + phone + tablet (this handoff) | `main` (page as of 13e8d4c, 07.12.2026) |
| v3 desktop (client round) | tag `archive/homepage-v3` |
| Demo shown to the client, 24.11.2026 | tag `homepage-demo-2026-11-24` |

When `homepage/index.html` changes, update the affected documents here in the same branch, and the commit named above.

Names such as “Mobile 11” or “Tablet 1–21” refer to commit subjects in the git history (`git log --oneline --grep "Mobile 11"`);
a shallow clone (`--depth 1`) does not have them.

## Files in this folder

```
handoff/
  README.md            this overview
  content.md           all copy
  sections.md          section contracts and behaviour
  responsive.md        breakpoints and per-range layout
  styleguide.md        colour, corners, actions, focus, motion
  assets.md            fonts, images, data, dependencies
  open-questions.md    decisions, missing content, known issues
  tools.md             the Blend tools and the current-site map
  tools/               morph studio, press tuner, style generator (single files + sources)
  sitemap/             map of the current trycomp.ai (29 templates, 264 URLs)
```
