"""Build the Adtrix V1 mockup site.

    python tools/build_site.py

Writes every generated page into designs/v1/home/ and refreshes the shared
header + footer inside the hand-written index.html and about.html.
Safe to re-run.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from content.catalog import ELV, IT, SOLUTIONS, by_slug  # noqa: E402
from partials import SPRITE, header, footer, url  # noqa: E402
import templates  # noqa: E402

SITE = HERE.parent / "designs" / "v1" / "home"


def write(rel, html):
    path = SITE / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8", newline="\n")
    return rel


def refresh_handwritten(name, active):
    """Swap the shared regions of a hand-written root page for the generated ones."""
    path = SITE / name
    s = path.read_text(encoding="utf-8")
    a = s.index("<!-- ============ ICON SPRITE")
    b = s.index("<!-- ================= TOP BAR")
    c = s.index("<main>")
    s = s[:a] + SPRITE + "\n" + header("", active) + s[c:]
    f0 = s.index("<!-- ================= FOOTER")
    f1 = s.index('<script src="js/main.js">')
    s = s[:f0] + footer("") + s[f1:]
    # demo forms are handled by main.js
    s = s.replace(' onsubmit="event.preventDefault(); this.classList.add(\'is-sent\');"', "")
    s = s.replace('<form class="qform reveal">', '<form class="qform demo-form reveal">')
    if name == "index.html":
        s = link_home_body(s)
    path.write_text(s, encoding="utf-8", newline="\n")
    return name


def link_home_body(s):
    """Point Home page cards at the real pages."""
    names = {}
    for kind, items in (("elv", ELV), ("it", IT)):
        for i in items:
            names[i["name"].replace("&", "&amp;")] = url("", kind, i["slug"])

    def svc(m):
        href = names.get(m.group(2))
        return m.group(0) if not href else m.group(1) + m.group(2) + m.group(3) + f'href="{href}"'

    s = re.sub(r'(<article class="svc">.*?<h3>)(.*?)(</h3>.*?)href="#"', svc, s)
    for sol in SOLUTIONS:
        s = s.replace(f'<a href="#" class="ind reveal" style="background-image:url(\'images/{sol["img"]}\')">',
                      f'<a href="{url("", "sol", sol["slug"])}" class="ind reveal" style="background-image:url(\'images/{sol["img"]}\')">')
    s = s.replace('<a href="#" class="btn btn--outline">View All Products', '<a href="products/index.html" class="btn btn--outline">View All Products')
    return s


def main():
    from content import elv_services, it_services, solutions, products, legal
    import templates_pages as tp

    out = [refresh_handwritten("index.html", "home"), refresh_handwritten("about.html", "about")]
    for d in elv_services.PAGES:
        out.append(write(f"elv-services/{d['slug']}.html", templates.service_page("elv", d)))
    for d in it_services.PAGES:
        out.append(write(f"it-services/{d['slug']}.html", templates.service_page("it", d)))
    for d in solutions.PAGES:
        out.append(write(f"solutions/{d['slug']}.html", templates.solution_page(d)))
    out.append(write("products/index.html", tp.catalogue(products.PRODUCTS)))
    for p in products.PRODUCTS:
        out.append(write(f"products/{p['slug']}.html", tp.product_page(p, products.PRODUCTS)))
    out.append(write("contact.html", tp.contact_page()))
    out.append(write("quote.html", tp.quote_page()))
    for slug, d in (("privacy-policy", legal.PRIVACY), ("terms-of-service", legal.TERMS)):
        out.append(write(f"{slug}.html", tp.legal_page(slug, d["title"], d["intro"], d["sections"], d["desc"])))
    out.append(write("404.html", tp.not_found_page()))

    # every catalogue entry must have a page
    assert {d["slug"] for d in elv_services.PAGES} == {s["slug"] for s in ELV}
    assert {d["slug"] for d in it_services.PAGES} == {s["slug"] for s in IT}
    assert {d["slug"] for d in solutions.PAGES} == {s["slug"] for s in SOLUTIONS}

    print(f"wrote {len(out)} files")


if __name__ == "__main__":
    main()
