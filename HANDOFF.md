# Handoff: how to work on this repo

For a designer or developer picking up the Comp AI homepage. Read `README.md` first (files, fonts, running it), then this.
To build the page, the full spec is in [`handoff/`](handoff/README.md).

## 1. One version: `main`

- `main` is the only live version of the page: desktop, tablet and phone in `homepage/index.html`.
- Everything older is kept as **tags**, not branches. Tags never move, so nothing there can be broken by accident.
  - `archive/*` tags: old working branches (sections, rounds, experiments), kept for reference only.
  - `homepage-demo-2026-11-24` and the other `homepage-*` tags: versions shown to the client.
- To look at an old state without touching `main`:

```bash
git switch --detach archive/homepage-v3
```

- To get back to the current page:

```bash
git switch main
```

## 2. Getting started

1. Clone the repo:

```bash
git clone https://github.com/michaupac-tonik/CompAI-demos.git
```

2. Add the fonts to `homepage/assets/fonts/`. The list of files is in `README.md`. Get the files from the team; they are licensed, so never commit them (`.gitignore` already skips the folder).
3. Serve the page:

```bash
python3 -m http.server 8800 --directory homepage
```

4. Open http://localhost:8800/.

## 3. Day-to-day git

- **One branch per task**, cut from an up-to-date `main`:

```bash
git switch main && git pull && git switch -c fix/pricing-copy
```

- **Small commits with plain names** that say what changed and where, for example `Tablet 18: 09 CTA 96 top and bottom` or `05: story cards open one at a time`.
- **Before merging**, check the page at 1440 (desktop), around 900 (tablet) and 390 (phone). Then merge the branch into `main`:
  - either open a pull request on GitHub and merge it there;
  - or merge locally with `git switch main && git merge --no-ff fix/pricing-copy && git push`.
- Delete the branch once merged. To keep it for reference, tag it `archive/<name>` first.
- **Never commit** fonts, `.claude/`, `_local/` or anything with keys (`.env*`).

## 4. Breakpoints and where the CSS lives

| Range | Name | Notes |
|---|---|---|
| ≥ 1024 | desktop | Checked from 1440 up; 1024–1439 must not break. |
| 768–1023 | tablet | From 800, 03 and the 08 quote go side by side (print beside the text). Below 800 they stack as on a phone. |
| ≤ 767 | phone | |

In `homepage/index.html` (one file: styles, markup, scripts), search for these headers:

- `MOBILE (v3, from 07.12)`: the block for everything below 1024 (phone and tablet). Rules that only apply at 767 and below sit in their own `(max-width: 767px)` queries.
- `TABLET (v3, from 07.12)`: the tablet blocks, `(min-width: 768px) and (max-width: 1023px)` and `(min-width: 800px) and (max-width: 1023px)`. Nothing in them reaches desktop or phone.
- Desktop rules are the base styles and `(min-width: 1024px)` queries.

House rules for the CSS:

- **Phone and tablet rules use `html:not(#_)` in front of the selector.** This raises their specificity above the section's desktop rules without `!important`.
- **Never use `display: contents`.** In section 04 it blanked the page from 03 down in Safari on iOS. Test on a real iPhone when you change layout there.
- **Width checks in scripts go through `matchMedia`/`innerWidth` guards** such as `(max-width: 1023px)`. Before you change behaviour for one size, find the guard and keep the other sizes as they are.
- **Changing one size must not move another.** When you change tablet, check that desktop and phone are unchanged.

## 5. Styleguide

- `styleguide/typography.md`: type roles and sizes for desktop, tablet and phone.
  - The rule: Light 300 above 16 px, Book 400 at 16 px and below.
  - Mono only in eyebrows, labels and tertiary actions; never in the nav or buttons.
- `styleguide/layout.md`: spacing scale, margins, section heads, then breakpoints and the phone and tablet layouts (rhythm 96, what goes side by side from 800).
- `tokens/comp-ai-colours.css`: brand colours.
  - On light sections the mint→cyan of the buttons leads, with greys rather than forced colour.
  - Red is used only for function (errors, risk).
- Both styleguide files are marked work in progress. Update them in the same branch as the page whenever you change a type size or a spacing.

## 6. Vercel (client preview links)

- **Vercel is not connected to this GitHub repo.** Pushing to GitHub, merging or deleting branches deploys nothing and cannot change a link the client has.
- Client previews are deployed by hand with the Vercel CLI, from a local folder outside git (`_local/<project>/`, ignored by git). That folder holds a built copy of the page and a `.vercel/` link to its Vercel project.
- **Each version shown to the client has its own Vercel project.** To show a new version, make a new folder and a new project. Do not redeploy over the project the client already has unless they should see the change at that link.
- Deploying publishes to the client: agree it with the project lead first.

## 7. Where things stand (07.12.2026)

- Desktop is the v3 layout after the client round.
- Phone is fully laid out.
- Tablet is laid out section by section ("Tablet 1–21" in the history), with these decisions:
  - 03 and the 08 quote go side by side from 800;
  - 05 uses the phone's story cards and Add framework scroll;
  - 06 has a left-aligned head;
  - pricing uses the phone accordion, with the presets under the calculator;
  - the footer links are denser;
  - motion follows the phone below 1024.
- `styleguide/*` is still marked work in progress. Nothing has been turned into tokens or components yet.
