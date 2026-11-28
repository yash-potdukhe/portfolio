# Yash Potdukhe’s portfolio

A static portfolio with a homepage and a project list.

## Preview locally

Run the following from the repository root and open the URL printed by Python.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Edit `dist/index.html` for the homepage and `dist/projects/index.html` for the project list. Each entry has a short description, a repo link, and a link to the live site.

## Make a change

Branch from the latest `main`, run `python3 scripts/check.py`, and open a pull request against `main`. GitHub Actions checks each PR. Merging a PR deploys `dist/` through GitHub Pages.
