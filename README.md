# Comp AI — homepage

Design reference for the new Comp AI homepage, built as one static HTML page.
`main` is the only version: desktop, tablet and phone. Earlier rounds and working branches are kept as `archive/*` tags.
New to the repo? Read [HANDOFF.md](HANDOFF.md): git workflow, breakpoints, house rules, Vercel.
Building the page? Read [handoff/README.md](handoff/README.md): copy, section contracts, responsive, styleguide, assets, open questions.

## Files

```
HANDOFF.md              how to work on this repo (start here)
handoff/                developer handoff: copy, section contracts, responsive, styleguide, assets, open questions,
                        the Blend tools and the map of the current site
homepage/
  index.html            the homepage: all sections, styles and scripts in one file (desktop ≥1024, tablet 768–1023, phone ≤767)
  assets/img/           logo (mark + wordmark), nav chevron, share image (og:image), G2 mark (official, white);
                        customers/: customer logos from their own sites (Zernio, Luthor AI, RiskInMind, CAP, Anodes AI);
                        trust/: three motifs for the 06 windows (fetched at runtime)
  assets/js/            shapes-phase.js: data for every fingerprint print; word-fields.js: the 09 wordmark print
  assets/fonts/         Favorit fonts (not in git, see Fonts)
tokens/
  comp-ai-colours.css   brand colour tokens (reference; not linked by index.html yet)
styleguide/             work in progress, see the banner in each file
  layout.md             layout v0.2: spacing scale, margins, section heads, breakpoints, phone and tablet
  typography.md         type system v0.2: scale, roles, weights; phone and tablet sizes (implemented in index.html)
```

## Run it

Serve the `homepage/` folder over HTTP (the 06 windows fetch their motifs from `assets/img/trust/`):

```bash
python3 -m http.server 8800 --directory homepage
```

Then open http://localhost:8800/. Without the fonts (below) the page falls back to system fonts; everything else works.

## Fonts

The page uses ABC Favorit Pro (Light 300 for text above 16px, Book 400 for text at 16px and below; Medium 500 is loaded but parked) and ABC Favorit Mono (Book; Light is loaded but unused).
The font files are licensed and are not committed. Put these files into `homepage/assets/fonts/`:

- `ABCFavoritPro-Light.woff2`, `ABCFavoritPro-Book.woff2`, `ABCFavoritPro-Medium.woff2`
- `ABCFavoritMono-Light-Trial.woff2`, `ABCFavoritMono-Book-Trial.woff2`

Favorit Mono is a trial cut in this reference; production needs the licensed files.

## Versions

| Version | Date | Where |
|---|---|---|
| Demo shown to the client | 24.11.2026, 13:07 | tag `homepage-demo-2026-11-24` |
| Clean copy after the meeting fixes | 24.11.2026, evening | tag `archive/main-2026-11` |
| v3 desktop (client round) | 25.11–27.11.2026 | tag `archive/homepage-v3` |
| v3 desktop + phone + tablet | from 07.12.2026 | `main` |
