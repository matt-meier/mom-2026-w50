# MakeoverMonday 2026 Week 50: New Year's Resolutions Data App

A mobile-first, self-contained scrolling Data App built for GitHub Pages and Tableau Public Web Page embedding.

## Files Included
- `index.html`: Self-contained application (all CSS and vanilla JS inlined; zero Tableau Extensions API dependencies).
- `data.json`: Compact, pre-aggregated, schema-validated JSON payload (zero PII, zero `NaN` values).
- `serve.py`: Optional local preview server for Windows/macOS testing (`py serve.py` -> `http://127.0.0.1:8080/`). Not required on GitHub Pages.

## Data Sources
- **Tweet Corpus:** CrowdFlower (2015 New Year's Resolutions, Twitter; 5,002 U.S. tweets from Dec 21, 2014 to Jan 2, 2015).
- **Per-Capita Normalization:** U.S. Census Bureau, Population Division, July 1, 2014 Resident Population Estimates (50 states + DC; 318.86M residents).

## Deploy to GitHub Pages
1. Create a **Public** GitHub repository (for example, `mom-2026-w50-resolutions`).
2. Upload `index.html` and `data.json` to the root of the `main` branch.
3. Open **Settings -> Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, and click **Save**.
4. Open `https://<your-username>.github.io/<repo-name>/` and embed that HTTPS URL in a Tableau Public Web Page object (`1201 x 741` px desktop frame plus a Phone layout).
