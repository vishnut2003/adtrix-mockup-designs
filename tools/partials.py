"""Shared page parts for the V1 site (head, header, footer, quote CTA...).

Markup mirrors the approved V1 home page exactly. `R` is the path back to
the site root: "" for root pages, "../" for pages in a subfolder.
"""
from html import escape
from pathlib import Path

from content.catalog import ELV, IT, SOLUTIONS, PRODUCT_CATS

HERE = Path(__file__).parent
SPRITE = (HERE / "partials" / "sprite.html").read_text(encoding="utf-8")

PHONE = "+91 88896 42916"
TEL = "tel:+918889642916"
EMAIL = "adtrixtechnology@gmail.com"
WA = "https://wa.me/918889642916"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Sector+O+Mansarover+Lucknow+226012"


def e(text):
    """Escape plain text for HTML (keeps & < > safe)."""
    return escape(text, quote=False)


def url(R, kind, slug=None):
    if kind == "elv":
        return f"{R}elv-services/{slug}.html"
    if kind == "it":
        return f"{R}it-services/{slug}.html"
    if kind == "sol":
        return f"{R}solutions/{slug}.html"
    if kind == "cat":
        return f"{R}products/index.html?cat={slug}"
    if kind == "prod":
        return f"{R}products/{slug}.html"
    raise ValueError(kind)


def quote_url(R, service=None, product=None):
    q = []
    if service:
        q.append("service=" + service.replace(" ", "+").replace("&", "%26"))
    if product:
        q.append("product=" + product.replace(" ", "+").replace("&", "%26"))
    return f"{R}quote.html" + ("?" + "&amp;".join(q) if q else "")


# ---------------------------------------------------------------- head
def head(title, desc, R):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" type="image/png" href="{R}images/logo-symbol.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{R}css/style.css">
</head>
<body>

"""


# ---------------------------------------------------------------- top bar + header
def _drop_item(href, icon, name, short):
    return (f'<li><a href="{href}" class="drop__item"><span class="drop__ic"><svg><use href="#{icon}"/></svg></span>'
            f'<span class="drop__txt"><strong>{e(name)}</strong><small>{e(short)}</small></span></a></li>')


def _social():
    return """<div class="social">
        <a href="#" aria-label="Facebook"><svg><use href="#i-fb"/></svg></a>
        <a href="#" aria-label="X / Twitter"><svg><use href="#i-x"/></svg></a>
        <a href="#" aria-label="LinkedIn"><svg><use href="#i-in"/></svg></a>
        <a href="#" aria-label="Instagram"><svg><use href="#i-ig"/></svg></a>
      </div>"""


def header(R, active=""):
    """active: home | about | products | it | elv | solutions | contact | ''"""
    def act(key):
        return " is-active" if key == active else ""

    def cur(key):
        return ' aria-current="page"' if key == active else ""

    prod = "\n              ".join(_drop_item(url(R, "cat", c["slug"]), c["icon"], c["nav"], c["short"]) for c in PRODUCT_CATS)
    it = "\n              ".join(_drop_item(url(R, "it", s["slug"]), s["icon"], s["nav"], s["short"]) for s in IT)
    elv = "\n                ".join(_drop_item(url(R, "elv", s["slug"]), s["icon"], s["nav"], s["short"]) for s in ELV)
    sol = "\n                ".join(_drop_item(url(R, "sol", s["slug"]), s["icon"], s["nav"], s["short"]) for s in SOLUTIONS)
    logo_text = '<span class="logo__text"><strong>ADTRIX</strong><small>Technology</small></span>'
    mark = f'<img class="logo__mark" src="{R}images/logo-symbol.png" alt="" width="253" height="160">'
    return f"""<!-- ================= TOP BAR ================= -->
<div class="topbar">
  <div class="container topbar__inner">
    <ul class="topbar__info">
      <li><svg class="ic"><use href="#i-pin"/></svg> 2/283 Sector-O, Mansarover, Lucknow</li>
      <li><svg class="ic"><use href="#i-mail"/></svg> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li class="hide-md"><svg class="ic"><use href="#i-clock"/></svg> Mon – Sat : 9:00 AM – 7:00 PM</li>
    </ul>
    <div class="topbar__right">
      <a class="topbar__phone" href="{TEL}"><svg class="ic"><use href="#i-phone"/></svg> {PHONE}</a>
      {_social()}
    </div>
  </div>
</div>

<!-- ================= HEADER ================= -->
<header class="header" id="header">
  <div class="container header__inner">
    <a href="{R}index.html" class="logo" aria-label="Adtrix Technology home">
      {mark}
      {logo_text}
    </a>

    <nav class="nav" id="nav" aria-label="Main">
      <div class="nav__top">
        <a href="{R}index.html" class="logo logo--light" aria-label="Adtrix Technology home">{mark}{logo_text}</a>
        <button class="nav__close" aria-label="Close menu"><svg><use href="#i-close"/></svg></button>
        <p>IT development &amp; electronic security, Lucknow · Pan-India</p>
      </div>
      <ul class="nav__list">
        <li><a href="{R}index.html" class="nav__link{act('home')}"{cur('home')}><span class="nav__ic"><svg><use href="#i-home"/></svg></span>Home</a></li>
        <li><a href="{R}about.html" class="nav__link{act('about')}"{cur('about')}><span class="nav__ic"><svg><use href="#i-users"/></svg></span>About</a></li>
        <li class="has-drop">
          <button class="nav__link{act('products')}" aria-expanded="false"><span class="nav__ic"><svg><use href="#i-cctv"/></svg></span>Products <svg class="ic-sm"><use href="#i-chev"/></svg></button>
          <div class="drop">
            <ul class="drop__list">
              {prod}
            </ul>
            <a href="{R}products/index.html" class="drop__foot">View all products <svg class="ic"><use href="#i-arrow"/></svg></a>
          </div>
        </li>
        <li class="has-drop">
          <button class="nav__link{act('it')}" aria-expanded="false"><span class="nav__ic"><svg><use href="#i-cpu"/></svg></span>IT Development <svg class="ic-sm"><use href="#i-chev"/></svg></button>
          <div class="drop">
            <ul class="drop__list">
              {it}
            </ul>
            <a href="{R}index.html#services" class="drop__foot">View all IT services <svg class="ic"><use href="#i-arrow"/></svg></a>
          </div>
        </li>
        <li class="has-drop has-drop--mega">
          <button class="nav__link{act('elv')}" aria-expanded="false"><span class="nav__ic"><svg><use href="#i-shield"/></svg></span>ELV Services <svg class="ic-sm"><use href="#i-chev"/></svg></button>
          <div class="drop drop--mega">
            <div class="drop__feature" style="background-image:url('{R}images/hero-elv.jpg')">
              <span class="drop__eyebrow">ELV Services</span>
              <h4>Every low-voltage system, one accountable team</h4>
              <p>We survey, design, install and maintain, so your building systems work together from day one.</p>
              <a href="{R}quote.html" class="btn btn--accent btn--sm">Book a Free Site Survey <svg class="ic"><use href="#i-arrow"/></svg></a>
              <a href="{TEL}" class="drop__phone"><svg class="ic"><use href="#i-phone"/></svg>{PHONE}</a>
            </div>
            <div class="drop__main">
              <div class="drop__head"><span>11 ELV services</span><a href="{R}index.html#services">View all <svg class="ic"><use href="#i-arrow"/></svg></a></div>
              <ul class="drop__list drop__list--3">
                {elv}
              </ul>
            </div>
          </div>
        </li>
        <li class="has-drop has-drop--mega">
          <button class="nav__link{act('solutions')}" aria-expanded="false"><span class="nav__ic"><svg><use href="#i-building"/></svg></span>Solutions <svg class="ic-sm"><use href="#i-chev"/></svg></button>
          <div class="drop drop--mega">
            <div class="drop__feature" style="background-image:url('{R}images/ind-industrial.jpg')">
              <span class="drop__eyebrow">Industry Solutions</span>
              <h4>Security and technology built around your sector</h4>
              <p>Every industry has its own risks. We plan systems that fit your site, your rules and your budget.</p>
              <a href="{R}contact.html" class="btn btn--accent btn--sm">Talk to an Expert <svg class="ic"><use href="#i-arrow"/></svg></a>
              <a href="{TEL}" class="drop__phone"><svg class="ic"><use href="#i-phone"/></svg>{PHONE}</a>
            </div>
            <div class="drop__main">
              <div class="drop__head"><span>Industries we serve</span><a href="{R}index.html#industries">View all <svg class="ic"><use href="#i-arrow"/></svg></a></div>
              <ul class="drop__list drop__list--3">
                {sol}
              </ul>
            </div>
          </div>
        </li>
        <li><a href="{R}contact.html" class="nav__link{act('contact')}"{cur('contact')}><span class="nav__ic"><svg><use href="#i-mail"/></svg></span>Contact</a></li>
      </ul>
      <div class="nav__bottom">
        <div class="nav__contact">
          <a href="{TEL}" class="nav__call"><span><svg><use href="#i-phone"/></svg></span><div><small>Call us now</small><strong>{PHONE}</strong></div></a>
          <div class="nav__quick">
            <a href="{WA}" aria-label="WhatsApp"><svg><use href="#i-wa"/></svg>WhatsApp</a>
            <a href="mailto:{EMAIL}" aria-label="Email"><svg><use href="#i-mail"/></svg>Email</a>
          </div>
        </div>
        <a href="{R}quote.html" class="btn btn--accent btn--block nav__cta-mobile">Get a Free Quote <svg class="ic"><use href="#i-arrow"/></svg></a>
        <div class="nav__meta">
          <span><svg class="ic"><use href="#i-clock"/></svg>Mon – Sat · 9 AM – 7 PM</span>
          {_social()}
        </div>
      </div>
    </nav>

    <div class="header__actions">
      <a href="{R}quote.html" class="btn btn--primary btn--sm header__cta">Get a Free Quote</a>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false"><svg><use href="#i-menu"/></svg></button>
    </div>
  </div>
</header>

"""


# ---------------------------------------------------------------- footer
FOOTER_SERVICES = [("elv", "cctv-surveillance", "CCTV Surveillance"), ("elv", "biometric-access-control", "Access Control & Biometrics"),
                   ("elv", "fire-detection-alarm", "Fire Alarm Systems"), ("elv", "data-networking", "Networking & IT Infra"),
                   ("it", "erp-development", "ERP Development"), ("it", "web-design-development", "Web & Mobile Apps")]


def footer(R):
    svc = "".join(f'<li><a href="{url(R, k, s)}">{e(n)}</a></li>' for k, s, n in FOOTER_SERVICES)
    return f"""<!-- ================= FOOTER ================= -->
<footer class="footer">
  <div class="container footer__grid">
    <div class="footer__about">
      <a href="{R}index.html" class="footer-logo" aria-label="Adtrix Technology home"><img src="{R}images/logo-full.png" alt="Adtrix Technology Pvt. Ltd" width="434" height="440"></a>
      <p>Adtrix Technology Private Limited delivers electronic security, ELV systems and IT development services to homes, businesses and institutions across India.</p>
      <div class="social social--footer">
        <a href="#" aria-label="Facebook"><svg><use href="#i-fb"/></svg></a>
        <a href="#" aria-label="X / Twitter"><svg><use href="#i-x"/></svg></a>
        <a href="#" aria-label="LinkedIn"><svg><use href="#i-in"/></svg></a>
        <a href="#" aria-label="Instagram"><svg><use href="#i-ig"/></svg></a>
      </div>
    </div>
    <div>
      <h4>Quick Links</h4>
      <ul class="flinks">
        <li><a href="{R}index.html">Home</a></li><li><a href="{R}about.html">About Us</a></li><li><a href="{R}products/index.html">Products</a></li><li><a href="{R}index.html#industries">Solutions</a></li><li><a href="{R}quote.html">Get a Quote</a></li><li><a href="{R}contact.html">Contact Us</a></li>
      </ul>
    </div>
    <div>
      <h4>Our Services</h4>
      <ul class="flinks">
        {svc}
      </ul>
    </div>
    <div>
      <h4>Contact Us</h4>
      <ul class="fcontact">
        <li><svg><use href="#i-pin"/></svg><span>2/283 Sector-O, Mansarover,<br>Lucknow (U.P.) – 226012</span></li>
        <li><svg><use href="#i-phone"/></svg><a href="{TEL}">{PHONE}</a></li>
        <li><svg><use href="#i-mail"/></svg><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><svg><use href="#i-clock"/></svg><span>Mon – Sat : 9:00 AM – 7:00 PM</span></li>
      </ul>
      <a class="footer__map" href="{MAPS}" target="_blank" rel="noopener">View on Google Maps <svg><use href="#i-arrow"/></svg></a>
    </div>
  </div>
  <div class="footer__bottom">
    <div class="container footer__bottom-inner">
      <p>© 2026 Adtrix Technology Private Limited. All rights reserved.</p>
      <p><a href="{R}privacy-policy.html">Privacy Policy</a> · <a href="{R}terms-of-service.html">Terms of Service</a></p>
    </div>
  </div>
</footer>

<!-- Floating buttons -->
<a class="float-wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg><use href="#i-wa"/></svg></a>
<button class="to-top" id="toTop" aria-label="Back to top"><svg><use href="#i-up"/></svg></button>

"""


def tail(R):
    return f"""<script src="{R}js/main.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- shared sections
def service_options(selected=None):
    def opt(name):
        return f"<option selected>{e(name)}</option>" if name == selected else f"<option>{e(name)}</option>"
    elv = "".join(opt(s["name"]) for s in ELV)
    it = "".join(opt(s["name"]) for s in IT)
    prod = "".join(opt(c["name"]) for c in PRODUCT_CATS)
    return (f'<optgroup label="ELV &amp; Security">{elv}</optgroup>'
            f'<optgroup label="IT Development">{it}</optgroup>'
            f'<optgroup label="Products">{prod}</optgroup>'
            '<option>Other / Not sure yet</option>')


def quote_cta(R, heading="Secure. Smart. Scalable. Let's Plan Your System Today.",
              text="Tell us about your requirement and our experts will get back to you within 24 hours with a free consultation and a customised quotation.",
              selected=None):
    return f"""<!-- ================= QUOTE CTA ================= -->
<section class="quote" id="quote">
  <div class="container quote__grid">
    <div class="quote__text reveal">
      <span class="eyebrow eyebrow--light">Get a Free Quote</span>
      <h2>{heading}</h2>
      <p>{text}</p>
      <ul class="quote__contacts">
        <li><svg><use href="#i-phone"/></svg><a href="{TEL}">{PHONE}</a></li>
        <li><svg><use href="#i-mail"/></svg><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <form class="qform demo-form reveal">
      <h3>Request a Callback</h3>
      <div class="qform__row">
        <input type="text" placeholder="Your Name" required>
        <input type="tel" placeholder="Phone Number" required>
      </div>
      <input type="email" placeholder="Email Address">
      <select required>
        <option value="">Select a Service</option>
        {service_options(selected)}
      </select>
      <textarea rows="3" placeholder="Tell us briefly about your requirement"></textarea>
      <button class="btn btn--accent btn--block" type="submit">Get My Free Quote <svg class="ic"><use href="#i-arrow"/></svg></button>
      <p class="qform__ok">Thank you! Our team will call you shortly. (Demo form)</p>
    </form>
  </div>
</section>

"""


def page_hero(R, title_html, intro, crumbs, img):
    """crumbs: list of (label, href or None)"""
    parts = []
    for i, (label, href) in enumerate(crumbs):
        sep = '<svg><use href="#i-chev"/></svg>' if i else ""
        inner = f'<a href="{href}">{e(label)}</a>' if href else f'<span>{e(label)}</span>'
        cur = " is-current" if not href else ""
        parts.append(f'<span class="crumbs__i{cur}">{sep}{inner}</span>')
    trail = "".join(parts)
    deep = " crumbs--deep" if len(crumbs) > 2 else ""
    return f"""<!-- ================= PAGE BANNER ================= -->
<section class="page-hero" style="background-image:url('{R}images/{img}')">
  <div class="container page-hero__inner">
    <nav class="crumbs{deep}" aria-label="Breadcrumb">{trail}</nav>
    <h1>{title_html}</h1>
    <p>{intro}</p>
  </div>
</section>

"""


def page(R, title, desc, active, body):
    return head(title, desc, R) + SPRITE + "\n" + header(R, active) + "<main>\n\n" + body + "</main>\n\n" + footer(R) + tail(R)
