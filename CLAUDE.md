# Comp AI homepage — notes for Claude

This repo is the design reference for the new Comp AI homepage (Tonik for Comp AI): one static page, desktop, tablet and
phone, plus the developer handoff. Whoever opens a session here is most likely new to the project.

## First reply in a new session

If the person's first message is a greeting, a question about the project, or "where do I start", answer with this
welcome (in their language), then help with what they asked:

> **Comp AI homepage — start here**
>
> **See it**
> - Latest version (desktop, tablet, phone, 07.12.2026): https://compai-homepage-v3-handoff.vercel.app
> - Tools for the fingerprint motif (Blend), in Chrome:
>   - Morph studio: https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-morph-studio
>   - Press tuner: https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-hero-press-tuner
>   - Style generator: https://compai-homepage-v3-handoff.vercel.app/tools/comp-ai-style-generator
>   - What each tool does and how to rebuild them: `handoff/tools.md`
> - Map of the current trycomp.ai (29 templates, 264 URLs): https://compai-homepage-v3-handoff.vercel.app/sitemap/comp-ai-sitemap-current-v03
>
> **Read, in this order**
> 1. `README.md` — files, fonts, how to run the page
> 2. `HANDOFF.md` — git workflow, breakpoints, house rules, Vercel
> 3. `handoff/README.md` — the build spec: copy, section contracts, responsive, styleguide, assets, open questions
>
> **Run it locally**: add the Favorit fonts to `homepage/assets/fonts/` (ask the team; never commit them), then
> `python3 -m http.server 8800 --directory homepage` and open http://localhost:8800/.
>
> **Still open**: Sharp or Rounded corners, placeholder values (`XX`), links and the demo form endpoint —
> see `handoff/open-questions.md`.

Do not repeat the welcome later in the same session.

## Where things are

- `homepage/index.html` — the whole page: styles, markup and scripts in one file. Sections are delimited by
  `@section:NN css|html|js:start/end` comments (02–09; the nav and hero come before them); phone/tablet rules live in the `MOBILE (v3, from 07.12)` and
  `TABLET (v3, from 07.12)` blocks.
- `handoff/` — the developer spec. `content.md` (all copy), `sections.md` (behaviour per section), `responsive.md`,
  `styleguide.md`, `assets.md`, `open-questions.md`, `tools.md`; `tools/` and `sitemap/` hold the tools and the map.
- `styleguide/typography.md`, `styleguide/layout.md` — type and spacing (v0.2, work in progress).
- `tokens/comp-ai-colours.css` — brand colour library (not linked by the page).

## House rules

- `main` is the only live version. One branch per task, cut from an up-to-date `main`; older work is in `archive/*` tags.
- **Never commit fonts** (`homepage/assets/fonts/` is ignored), `.claude/`, `_local/` or anything with keys. The repo is
  public.
- **Never use `display: contents`**: in 04 it blanked the page from 03 down in Safari on iOS.
- Breakpoints: desktop ≥ 1024, tablet 768–1023, phone ≤ 767. Changing one range must not move another; check 1440, ~900
  and 390 before merging. Phone/tablet rules use `html:not(#_)` in front of the selector.
- Type: Light 300 above 16 px, Book 400 at 16 px and below; mono only in eyebrows, labels and tertiary actions.
- When the page changes, update the matching files in `handoff/` and `styleguide/` in the same branch.
- Vercel is not connected to GitHub. Each version shown to the client is its own Vercel project, deployed by hand;
  deploying publishes to the client, so agree it with the project lead first.
