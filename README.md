# yifanjiang-921.github.io

Personal homepage of Yifan Jiang (USC ISI).

## How to update
1. Edit content in `scripts/site_data.py` (profile, news, papers, service, media).
2. Run `python3 scripts/build.py` to regenerate `index.html`, `pub/index.html`, `cv/index.html`.
3. Commit and push. GitHub Pages serves the files directly (`.nojekyll`).

- Paper thumbnails: `assets/paper_image/`
- CV PDF: `assets/Resume_Yifan.pdf` (export from Overleaf and replace this file)
- Citation stats: `data/scholar.json`, refreshed daily by `.github/workflows/scholar.yml`
- Styles / scripts: `assets/site/style.css`, `assets/site/site.js`

The old Jekyll (academicpages) sources are still in the repo but are no longer built.
