# Balochistan Forest & Wildlife — Website (v2)

A complete, front-end-only redesign of the Balochistan Forest & Wildlife Department website.
HTML + CSS first, with one small vanilla-JS interaction layer. No backend, no build step required
to view the result.

## Deliverables

| File | What it is |
|---|---|
| **`BFWD-Website-v2.html`** | **Single portable file (3.8 MB).** All 28 pages, CSS, JS, 78 images and 16 real PDFs embedded. Open it by double-click — no server, no network needed. |
| `dist2/` | The normal multi-page site (28 `.html` files + `assets/`, `img/`, `downloads/`). Serve this folder. |
| `v2/` | Editable source: page templates, `parts/header.html`, `parts/footer.html`, `styles.css`, `styles-v2.css`, `js/app.js`, `img/`, `media/`, `downloads/`. |

## Pages (28)

Home · About · Vision & Mission · Organogram · Rules of Business · Our Team · Achievements ·
Departments & programmes · Forestry Wing · Wildlife Wing & protected areas · Soil Conservation ·
Forest resources & ecosystems · Ecotourism · Climate & carbon · Development portfolio ·
TBTTP · BCOP · Juniper Conservation · Rangeland Policy · Downloads · News & events · 3 news
article pages · Jobs & careers · Community forum · Feedback & grievance · Contact

## What is in it

**Cinematic video hero** — five 1600×900 clips (juniper highlands, Chiltan markhor, Hingol canyon,
Makran mangroves, rangelands at dusk) cross-fading on a **5 s** cycle. Every slide carries an **eager,
high-priority still** underneath the clip (never lazy-loaded), so the hero paints instantly and still
animates if video cannot autoplay. Alternating drift directions, pre-warmed clips, live word-switching
headline, caption rail with progress dots, keyboard arrows, hover-pause, notice card and figures pod.

**Live protected-area register** — the "Every protected area, live" section scrolls continuously row
by row (seamless `-50%` loop with duplicated rows), a live PKT clock ticks in the bar, a reading-light
sweep travels down the table, grouping dots are colour-coded, chips filter it live (the loop re-counts
and stays seamless), and the whole thing pauses on hover, focus or click.

**Pulse map** — a schematic Balochistan outline with 12 pulsing pins on real lon/lat positions, a
four-group colour legend, a scanning beam, and hover/tap cards linking straight to each area's page.

**Elevation journey** — a scroll-scrubbed climb from the Makran coast (0 m) to the juniper summits
(2,600 m): photographic backdrop cross-fading through five zones, parallax ridges, a trail marker that
climbs as you scroll, live altitude readout with progress meter, changing rainfall / temperature
figures, and a zone caption that links to the matching page.

**Loading animation** — branded preloader with logo ring, progress bar and percentage, dismissed on
`load` and skipped for `prefers-reduced-motion`.

**Motion everywhere, no dead static blocks** — auto-playing card sliders (departments) and image
gallery sliders with thumbnails (protected areas), two marquee bands, a live notices ticker, a
vertical kinetic strip, word-by-word heading reveals, counters, 3-D tilt cards, shine sweeps,
scroll reveals and a scroll-progress ring.

**Theme Studio** — Canopy (light), Nightwatch (dark), Heritage (sand) + "follow system", four accent
palettes (emerald, teal, ocean, amber) and a high-contrast toggle. Persisted in
`localStorage["bfwd.theme.v2"]`, applied before first paint so there is no flash.

**Floating pill navbar** — with dropdown mega-menus, ⌘K-style search dialog indexing all 15
destination pages with keyboard navigation, and a mobile drawer (kept outside the header so
`backdrop-filter` cannot trap it).

**Working functionality** — filter chips (protected-area register, downloads, jobs, forum threads),
live forum posting that appends a real thread, star-rating feedback with a reference receipt,
form validation and receipts, copy-to-clipboard, back-to-top dock.

**Real downloads** — 16 PDFs generated with ReportLab (Wildlife Act 2014, Protection Rules 2015,
Rules of Business, Draft Rangeland Policy 2026–2035, Wildlife Policy 2020, PC-I summaries, annual
report, workshop report, three service forms and more). They open as genuine PDFs.

## Rebuild

```bash
cd /home/user
python3 gen_pages.py      # inner-page templates -> v2/*.html
python3 gen_pages2.py     # forum, feedback, news articles
python3 make_pdfs.py      # 16 PDFs -> v2/downloads/
python3 build2.py         # v2/ -> dist2/ (header/footer injection, CSS concat, nav state)
python3 bundle2.py        # dist2/ -> BFWD-Website-v2.html (portable build)
```

Preview the multi-page build:

```bash
python3 -m http.server 8090 --bind 0.0.0.0 --directory dist2
```

QA scripts: `qa2.py` (all pages, console/404/overflow/broken-image sweep at 390 / 768 / 1440),
`qa_func.py` (click-path tests for filters, forum, rating, theme persistence, search, PDFs),
`qa_bundle.py` (portable build: 28 routes, image attach, blob PDF download).

## Notes on the portable build

- Hero `<video>` sources are dropped and the poster frames carry the hero as a cross-fading,
  drifting slideshow — the animation survives being opened from the filesystem.
- Images are stored once in a JS map and attached on load, so the file is 3.8 MB rather than 12 MB.
- PDF download links are re-pointed at in-memory blobs, so downloads work offline.
- Figures, phone numbers and vacancy data are illustrative for the redesign; replace with the
  department's verified record before publication.
