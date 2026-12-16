"""Check every local link in the V1 site.

    python tools/check_links.py

Fails (exit 1) if any href/src points at a missing file, any #fragment
points at a missing id, or any <use href="#i-..."> icon is not in the sprite.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

SITE = Path(__file__).parent.parent / "designs" / "v1" / "home"


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.uses = set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "use":
            self.uses.append(a.get("href", ""))
            return
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        style = a.get("style") or ""
        for m in re.finditer(r"url\('([^']+)'\)", style):
            self.refs.append(m.group(1))


def parse(path):
    c = Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def main():
    pages = sorted(SITE.rglob("*.html"))
    parsed = {p.resolve(): parse(p) for p in pages}
    problems, checked = [], 0
    for page, c in parsed.items():
        rel = page.relative_to(SITE.resolve())
        for u in c.uses:
            if u[1:] not in c.ids:
                problems.append(f"{rel}: missing icon {u}")
        for ref in c.refs:
            parts = urlsplit(ref)
            if parts.scheme in ("http", "https", "mailto", "tel") or ref.startswith("//"):
                continue
            checked += 1
            target = page if not parts.path else (page.parent / unquote(parts.path)).resolve()
            if not target.exists():
                problems.append(f"{rel}: broken link {ref}")
                continue
            if parts.fragment and target.suffix == ".html":
                ids = parsed.get(target) or parse(target)
                if parts.fragment not in ids.ids:
                    problems.append(f"{rel}: missing anchor {ref}")
    # css url() references
    css = SITE / "css" / "style.css"
    for m in re.finditer(r'url\("?([^")]+)"?\)', css.read_text(encoding="utf-8")):
        if not m.group(1).startswith(("http", "data:")):
            checked += 1
            if not (css.parent / m.group(1)).resolve().exists():
                problems.append(f"css/style.css: broken url {m.group(1)}")

    print(f"{len(pages)} pages, {checked} local references checked")
    for p in problems:
        print("  FAIL", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
