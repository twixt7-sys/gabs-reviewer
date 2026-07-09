# NCM 212 — Fluids & Electrolytes Reviewer

Interactive, mobile-responsive study site built from the full **NCM_20212_20F&E.pdf** (55 pages).

## What's included

- **13 complete lecture sections** with detailed notes, tables, and callouts
- **Flashcards** (by section or all)
- **Quiz center** — section quizzes, general bank (80 Q), rapid 10
- **Visualizations** — bilayer, I&O bars, compartments, Na/K pump, RAAS, tonicity, IV gauges, Rule of 9s, ABG map, ECG patterns
- **Quick reference** — normals & formulas
- **Local progress** saved in the browser

## How to open

JSON data must load over HTTP (not `file://`).

```bash
# from this folder
npx --yes serve -p 5173
```

Then open: http://localhost:5173

Or with Python:

```bash
python -m http.server 5173
```

## Structure

```
index.html
css/styles.css
js/app.js
data/
  nav.json
  quizzes.json
  01-foundations.json … 13-renal.json
```
