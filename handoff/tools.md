# Tools and the current-site map

Material made for the project that the developer can use alongside the page: three tools for the fingerprint (Blend)
motif, and the map of the current trycomp.ai.

## 1. Fingerprint (Blend) tools — `handoff/tools/`

The prints on the page (hero, 03–09) are drawn from point data on one shared lattice: `homepage/assets/js/shapes-phase.js`
(`window.BLEND_FIELDS`, 1480 × 1891, 28 px diamond pitch, shapes 6d / 7b / 8b). These tools were used to tune that engine
and to make new shapes in the same style. They are internal working tools: the interface is in **Polish**, they work best
in Chrome, and nothing in them is needed to build the page. Use them to tune the print or to add a shape.

| Tool | Open (one file, works from disk) | Source | What it does |
|---|---|---|---|
| **Morph studio** (“studio przejść”) | `comp-ai-morph-studio.html` ([online](https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-morph-studio)) | `morph-studio/studio.html` | Shape A morphs into B (and on) on hover, with the hero's interactions (press, heat map, touch ripple, intro). Import SVG / PNG / JPG; export a new `shapes-phase.js`; copy the parameters |
| **Press tuner** (“tuner nacisku”) | `comp-ai-hero-press-tuner.html` ([online](https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-hero-press-tuner)) | `press-tuner/tuner.html` | A white print with sliders for every press and morph parameter, a list of shapes, file import |
| **Style generator** (“generator stylu z grafiki”) | `comp-ai-style-generator.html` ([online](https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-style-generator)) | `style-generator/generator.html` | Turns a reference graphic into a line illustration in the fingerprint style: from a silhouette it draws new lines around a core; from a line drawing it carries its bands onto the lines (about 97 % match). Export SVG, a `.blend.json` shape, or send it straight to the studio's library |
| Test shape: head in profile | `morph-studio/shapes/head-profile-v01.svg` | `morph-studio/shapes/head_profile.py` | The head used in 04 and 06, drawn in the fingerprint style (pure Python, no dependencies) |

The excluded tool: `comp-ai-hero-beam-lab` (an earlier hero direction, not used).

### How they work

- The `comp-ai-*.html` files are self-contained: the shape data is inlined. Double-click to open, or send as one file.
- The sources (`studio.html`, `tuner.html`, `generator.html`) load the page's own data,
  `../../../homepage/assets/js/shapes-phase.js`, so they must be served over HTTP from the **repo root**:

```bash
python3 -m http.server 8800
```

  then open http://localhost:8800/handoff/tools/morph-studio/studio.html (and `press-tuner/tuner.html`,
  `style-generator/generator.html`).
- After changing a source or the shape data, rebuild the single-file versions:

```bash
python3 handoff/tools/morph-studio/build.py
```

```bash
python3 handoff/tools/press-tuner/build.py
```

```bash
python3 handoff/tools/style-generator/build.py
```

- Shapes added in the tools and slider settings are kept in the browser (`localStorage`), not in a file. To hand a shape
  over, send the downloaded `shapes-phase.js` or the `.blend.json`.
- A `shapes-phase.js` downloaded from the studio replaces `homepage/assets/js/shapes-phase.js`. Every print on the page reads
  it, so the change shows everywhere. Keep the lattice (1480 × 1891, 28 px) or the section prints will not line up.
- **Generator → studio:** “Wyślij do studia” (send to studio) adds the shape to the studio's library at once, when both
  tools are opened the same way (both from disk, or both from the same localhost). Otherwise download the `.blend.json` and
  load it in the studio with “Dodaj pliki…” (add files).
- A new head or another test shape: `python3 handoff/tools/morph-studio/shapes/head_profile.py`.
- Some comments inside the tools still describe the hero prototype they started from; the engine is the same as the hero's
  in `homepage/index.html`.

### Not the same as the page

The tools hold their own copy of the drawing engine, tuned as of 18.11.2026. The page's engine was refined after that
(section prints, mobile intro). Use the tools to explore shapes and parameters, then carry the chosen values into the page's
code by hand.

## 2. Map of the current site — `handoff/sitemap/comp-ai-sitemap-current-v03.html`

Online: https://compai-homepage-v3-handoff.vercel.app/sitemap/comp-ai-sitemap-current-v03

A map of the **current** trycomp.ai (as-is on 16.10.2026; /pricing checked on the live site on 21.10): **29 templates and
264 URLs**, each broken into its sections. It is not a new design. Every section of the current site is assigned to a module,
i.e. a block of the Sanity page builder in the Comp AI section contract (v0.12). The page is in Polish and opens with a
“how to read this file” panel for developers.

Use it for:

- **Scale:** which module appears on how many templates and URLs (for example `hero` on 23 templates / 86 URLs,
  `ctaBand` 20 / 84, `faq` 8 / 104).
- **Scope of the redesign:** Home, /demo (+ 4 framework variants), /pricing, /case-studies. The other templates stay as
  they are and only get the new nav and footer.
- **Schema planning:** which blocks are shared by many pages (hero, ctaBand, faq…).

How to read it:

- Top: global elements (announcementBar, navigation, footer) and services outside the domain (Docs on Mintlify, Trust
  Center, GitHub, Status).
- Legend: module · number of templates · number of URLs. A chip's colour is the same module across the file; a dashed chip
  is a proposed module with no entry in the contract yet.
- Column groups show where a page is reached from: Navigation, Footer · Resources, Guides, Compare, Legal.
- A card is a template: name, URL and ×N (how many pages use it). Rows are its sections from the top: the real heading on the
  live page on the left, the module on the right; “bez nagłówka” = a section without an H2.
- The page is as wide as a Figma board: scroll sideways or zoom out (Cmd −).

The new homepage's footer links (`content.md` → 09) follow the URL structure in this map.
