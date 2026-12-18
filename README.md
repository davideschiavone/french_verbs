# french_verbs

Simple app to review and exercise the conjugation of common French verbs in different tenses (without accents), available both as a Python CLI and as a mobile-friendly web app.

**Live Web App:** https://davideschiavone.github.io/french_verbs/

## Architecture (Single Source of Truth)

- `verbs.json` -- **Single source of truth** for all verbs, persons, tenses, verb categories, and tense rules. Edit this file to add or update verbs/rules for both the CLI and web app.
- `verbs.py` -- Simple Python CLI entry point and Conjugation Game.
- `ripassone.py` -- Ripassone (refresher) CLI module (tense rules, quick reference table, verb tables, guided walkthrough).
- `index.html`, `style.css`, `app.js` -- Static mobile-first web app reading `verbs.json` directly (ready for GitHub Pages).

## Modes

1. **Conjugation Game**: Quiz yourself on all verbs and persons across all tenses (including `subjonctif`) or a selected subset of tenses. Missed questions show what you wrote alongside the correct answer and a rule recap, and come back shortly after for extra practice.
2. **Ripassone**: Refresher mode with a guided walkthrough, tense rules & endings cheat sheet, quick reference summary table, and full verb conjugation tables.

## Run in Terminal (Python)

```bash
python3 verbs.py
```

## Run in Browser / Publish on GitHub Pages

Locally:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000` (from your computer or phone on the same Wi-Fi).

To publish on **GitHub Pages**: push to GitHub, then go to **Settings -> Pages -> Build and deployment -> Deploy from a branch** (`main`, `/ (root)`).
