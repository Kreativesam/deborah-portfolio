# Deborah Akinsiku — Portfolio

Single-file premium portfolio site (adapted 1:1 from the varcopruden.com layout).

- **index.html** — the complete self-contained site (all images and fonts embedded as data URIs, no external dependencies). Open it directly in a browser, or serve the folder with any static server (e.g. `python3 -m http.server 8000`, or `python3 serve.py`).
- **src/** — the editable source for `index.html`:
  - `src/index.template.html` — markup, styles and script with `{{IMG:name}}` / `{{FONT:weight}}` placeholders
  - `src/assets/img/*.webp` — optimized WebP artwork (hero 1920w, portrait 928w, process/services/workspace 1120w, industries 960w, quotes 1000–1120w, writing 840w)
  - `src/assets/fonts/font-400.woff2`, `font-500.woff2` — the two weights the site uses
  - `src/assets/fav-*.svg|png`, `src/assets/og-image.jpg` — favicons and social preview (1200×630)
- **build.py** — bundles `src/` into `index.html` (stdlib only). Run `python3 build.py` after any edit to `src/`; it fails loudly on unresolved tokens.
- **images/** — the original generated source images (JPEG) the WebP assets were derived from.
- **index.html is generated** — edit `src/index.template.html` (or swap an asset in `src/assets/`) and rebuild, rather than editing `index.html` directly.

## Highlights
- Single file: 1.29 MB, down from 5.04 MB (WebP artwork + WOFF2 fonts, 2 weights only; 27 images and 2 fonts inlined)
- Pixel-verified typography and responsive layout across 320–1920px, with no horizontal overflow
- Sticky scroll-scrubbed process section with image reel (rAF-throttled, respects reduced motion)
- Hero slider, industries card slider, quote slider, insights, subscribe, footer
- Working site search, progressive-enhancement no-JS fallbacks, native `<dialog>` privacy/terms policies
- Accessibility: skip link, `<main>` landmark, dialog semantics and focus management, `inert` inactive slides, labelled controls, AA contrast, `prefers-reduced-motion` support, screen-reader cues on new-tab links
- SEO/social: description, canonical, Open Graph/Twitter cards, JSON-LD, 1200×630 preview image
- Validated with axe-core (0 violations, desktop + mobile), html-validate, and 320–1920px overflow checks

## Editing
1. Edit `src/index.template.html` or replace files in `src/assets/`.
2. `python3 build.py`
3. Reload `index.html`.

Canonical and social URLs currently point at the Vercel production URL (`https://deborah-portfolio-eta.vercel.app/`); update them in `src/index.template.html` if a custom domain is attached.
