"""Check that both portfolio pages exist and their local links resolve."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path(__file__).resolve().parents[1] / "dist"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.targets.append(value)


def main():
    required = ("index.html", "projects/index.html", "style.css")
    errors = [f"Missing {name}" for name in required if not (SITE / name).is_file()]
    for page in sorted(SITE.rglob("*.html")):
        links = Links()
        links.feed(page.read_text(encoding="utf-8"))
        for value in links.targets:
            url = urlsplit(value)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (page.parent / unquote(url.path)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(SITE) or not target.is_file():
                errors.append(f"{page.relative_to(SITE)} has an invalid local link to {value}")

    if errors:
        raise SystemExit("\n".join(errors))
    print("Required pages and local links verified.")


if __name__ == "__main__":
    main()
