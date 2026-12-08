# Assets and dependencies

Everything the page loads, where it lives, and what the build must provide. The page has **no third-party dependencies**:
no frameworks, no CDN scripts, no web fonts from a service, no analytics. Everything is in `homepage/`.

## Fonts (licensed, not in git)

| Family in CSS | File | Weight | Used |
|---|---|---|---|
| `Favorit` (ABC Favorit Pro) | `ABCFavoritPro-Light.woff2` | 300 | Text above 16 px |
| `Favorit` | `ABCFavoritPro-Book.woff2` | 400 | Text at 16 px and below, buttons, nav |
| `Favorit` | `ABCFavoritPro-Medium.woff2` | 500 | Loaded but **not used** (parked). Drop it from the build. |
| `Favorit Mono` (ABC Favorit Mono) | `ABCFavoritMono-Book-Trial.woff2` | 400 | Eyebrows, `label-s`, tertiary actions |
| `Favorit Mono` | `ABCFavoritMono-Light-Trial.woff2` | 300 | Loaded but **not used**. Drop it from the build. |

- Put the files in `homepage/assets/fonts/` to run the reference. The folder is in `.gitignore`; the repo is public, so the
  font files must **never** be committed.
- The licence is the client's. Comp AI provides the production files for its own domain.
- **Favorit Mono is a trial cut** in this reference. Production needs the licensed Mono files; the metrics may differ
  slightly, so check the eyebrows and labels after the swap.
- `@font-face` uses `font-display: swap`. Fallback stacks: sans `ui-sans-serif, system-ui, -apple-system, "Helvetica Neue", Arial`;
  mono `ui-monospace, "SF Mono", Menlo`.
- Production: preload Light 300 and Book 400 (they set the hero), subset if the licence allows.

## Images

All in `homepage/assets/img/`.

| File | What | Notes |
|---|---|---|
| `logo-mark.svg` | Comp AI mark | Nav, footer, favicon, trust-center window in 06 |
| `logo-wordmark.svg` | “Comp AI” wordmark | Nav, footer |
| `chevron-nav.svg` | Nav dropdown chevron, 10 px | Rotates 180° when a menu is open |
| `g2-logo-white.svg` | Official G2 mark, white | Hero and footer rating. Keep it unaltered and in its circle, as G2's brand rules ask, and link the rating to the G2 profile |
| `share.jpg` | Open Graph / social share image | 200 KB |
| `customers/zernio.svg` | Zernio logo | 05 story card, 07 card |
| `customers/luthor-ai.svg` | Luthor AI logo | 07 card |
| `customers/cap.svg` | Cap logo | 05 story card |
| `customers/anodes-ai.svg` | Anodes AI icon | 05 story card |
| `customers/riskinmind.png` | RiskInMind icon (28 px) | 05 story card, 07 card |
| `trust/motif-1.svg` … `motif-3.svg` | The client's Blend motifs | Fetched by script (`fetch()`) and drawn as small animated tiles in 06. 85–160 KB each |

Customer logos were taken from the customers' own sites and from the trycomp.ai logo marquee (23.11.2026). Comp AI should
confirm it may show each of them.

### Inline SVG in `index.html`

The file is 1.1 MB mostly because of inline SVG:

- **Customer logos** in the hero's logo table and 07's logo row (Dub, Persona, Corgi, Transloadit, Unkey, Inference,
  Better Auth, SST, Papermark, OpenCode, Primer, Modash, Dash Social, Assignar), each sized by a `--lh` custom property
  (its optical height in px).
- **Tool logos** for 03 (“Connected to your stack”): one sprite (`.lg-sprite`) referenced by all five tabs. Source:
  gilbarbara/logos, CC0.
- **Icons**: chevrons, stars, checks, social marks, mega-menu icons. One chevron path for every action:
  `M5.5 3.5 10.5 8l-5 4.5`.
- **Encoded shape data** inside scripts (for example the profile head `PERSON` in 04 and 05).

In production, move the logos to files or a sprite and the shape data to modules, so the HTML stays small.

## Generative art (canvas)

Every print, fingerprint and dotted motif on the page is drawn at runtime on `<canvas>` with the **2D context** (no WebGL),
from point data on one shared lattice (1480 × 1891, 28 px diamond pitch):

| Data file | Global | What it holds | Used by |
|---|---|---|---|
| `assets/js/shapes-phase.js` (270 KB) | `window.BLEND_FIELDS` | The fingerprint shapes (6d, 7b, 8b): per-point ridge phase, width and mask | Hero print (`#print`), 04's print and window, the 05 background, 06's print, 07's card art, the 08 quote print |
| `assets/js/word-fields.js` (180 KB) | `window.WORD_FIELDS` | Two shapes on the same lattice, the “Comp AI” wordmark | The wordmark behind the 09 CTA (`canvas.word-09`) |

Both are plain scripts that set a global; `index.html` loads them with `<script src>` before the code that reads them
(this works from disk too). **Serve the page over HTTP** anyway: the 06 windows `fetch()` their motifs from
`assets/img/trust/` (l.7589), which fails when the file is opened from disk.

Colours used by the prints: mint `#24FF63` to cyan `#00FFEE` (top to bottom) on dark grounds; on the paper sections the
prints use the same pair at reduced opacity, or greys. See `sections.md` for each print's behaviour.

## Scripts

All inline in `index.html`, one IIFE per feature, mostly grouped by section between `<!-- @section:NN js:start -->` and
`<!-- @section:NN js:end -->`. No build step, no modules, no external libraries. Browser APIs used:
`IntersectionObserver`, `matchMedia`, `requestAnimationFrame`, `ResizeObserver`, `MutationObserver`, `Path2D`,
`localStorage` (the Sharp/Rounded switch only), `fetch` (the trust motifs only).

## What a production build needs

- The five font files above (three if the unused weights are dropped), licensed.
- `assets/img/*` as listed.
- The two shape data files, or the same data in a module format.
- A real endpoint for the footer email form (`POST /book-a-demo` today; see `open-questions.md`).
- A source for the G2 rating (4.7 today, hard-coded; meant to come from the CMS).
