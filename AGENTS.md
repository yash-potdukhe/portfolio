# Repository workflow

- Make every change on a branch based on the latest `main` and open a pull request into `main`.
- Run `python3 scripts/check.py` before opening the pull request.
- Keep public site files in `dist/`. GitHub Pages publishes that directory after changes merge into `main`.

## Local preview

From the repository root, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist` and open the URL printed by Python.

Edit `dist/index.html` for the homepage and `dist/projects/index.html` for the project list. Each project entry has a description, a repo link, and a live-site link.
