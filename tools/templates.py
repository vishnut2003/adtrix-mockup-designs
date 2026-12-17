"""Page templates for the V1 inner pages. Each returns a full HTML page."""
from content.catalog import ELV, IT, SOLUTIONS, PRODUCT_CATS, by_slug
from partials import e, url, quote_url, enq, page, page_hero, quote_cta, TEL, PHONE, WA, EMAIL

ELV_BY, IT_BY, SOL_BY, CAT_BY = by_slug(ELV), by_slug(IT), by_slug(SOLUTIONS), by_slug(PRODUCT_CATS)

R = "../"   # every template page lives one folder down

DEFAULT_STEPS = {
    "elv": [("i-chat", "Free Site Survey", "Our engineer visits, checks the layout, power and cabling routes, and understands your risks."),
            ("i-pen", "Design & Quotation", "You get a clear system design and an itemised quote, with no hidden extras."),
            ("i-wrench", "Installation & Testing", "Neat, labelled installation by our own team, tested end-to-end before handover."),
            ("i-headset", "Training & AMC", "We train your staff and keep the system healthy with service visits and AMC plans.")],
    "it": [("i-chat", "Discovery", "We study your business, users and goals, and agree a clear scope and timeline."),
           ("i-pen", "Design & Prototype", "Wireframes and clickable designs you approve before a line of code is written."),
           ("i-cpu", "Build & Test", "Agile development in short sprints, with regular demos and thorough testing."),
           ("i-headset", "Launch & Support", "Go-live, training and ongoing maintenance, updates and improvements.")],
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c}><use href="#{name}"/></svg>'


def checklist(items):
    return "<ul class=\"checklist\">" + "".join(f"<li>{icon('i-check')}{e(t)}</li>" for t in items) + "</ul>"


def steps(items):
    out = []
    for i, (ic, h, p) in enumerate(items, 1):
        out.append(f'<li class="step reveal"><span class="step__no">{i:02d}</span><div class="step__ic">{icon(ic)}</div><h3>{e(h)}</h3><p>{e(p)}</p></li>')
    return '<ol class="steps">' + "".join(out) + "</ol>"


def faqs(items):
    out = []
    for i, (q, a) in enumerate(items):
        op = " open" if i == 0 else ""
        out.append(f'<details class="faq"{op}><summary>{e(q)}<span class="faq__ic">{icon("i-plus")}</span></summary><p>{e(a)}</p></details>')
    return "".join(out)


def svc_card(href, ic, name, text, link="Learn more"):
    return (f'<article class="svc reveal"><div class="svc__icon">{icon(ic)}</div><h3>{e(name)}</h3><p>{e(text)}</p>'
            f'<a href="{href}" class="svc__link">{link} {icon("i-arrow")}</a></article>')


def sidebar(kind, current):
    items = ELV if kind == "elv" else IT
    label = "ELV Services" if kind == "elv" else "IT Services"
    lis = "".join(
        f'<li><a href="{url(R, kind, s["slug"])}" class="side-nav__item{" is-current" if s["slug"] == current else ""}">'
        f'{icon(s["icon"])}<span>{e(s["nav"])}</span>{icon("i-arrow", "side-nav__go")}</a></li>' for s in items)
    name = (ELV_BY if kind == "elv" else IT_BY)[current]["name"]
    return f"""<aside class="side">
      <div class="side-card side-nav">
        <h4>{label}</h4>
        <ul>{lis}</ul>
      </div>
      <div class="side-card side-cta">
        <span class="side-cta__ic">{icon("i-headset")}</span>
        <h4>Need help choosing?</h4>
        <p>Talk to an Adtrix expert for honest advice and a free site survey.</p>
        <a href="{TEL}" class="side-cta__phone">{icon("i-phone")}{PHONE}</a>
        <a href="{quote_url(R, name)}" class="btn btn--accent btn--block"{enq(service=name)}>Get a Free Quote {icon("i-arrow", "ic")}</a>
      </div>
    </aside>"""


# =================================================================== service page (ELV + IT)
def service_page(kind, d):
    meta = (ELV_BY if kind == "elv" else IT_BY)[d["slug"]]
    group = "ELV Services" if kind == "elv" else "IT Development"
    ov = d["overview"]
    body = page_hero(R, d["h1"], d["intro"], [("Home", f"{R}index.html"), (group, f"{R}index.html#services"), (meta["name"], None)], d["banner"])

    paras = "".join(f"<p>{e(p)}</p>" for p in ov["body"])
    body += f"""<!-- ================= OVERVIEW ================= -->
<section class="section">
  <div class="container detail">
    <div class="detail__main">
      <div class="reveal">
        <span class="eyebrow">Overview</span>
        <h2>{e(ov["heading"])}</h2>
        <p class="lead">{e(ov["lead"])}</p>
        <img class="detail__img" src="{R}images/{d["img"]}" alt="{e(d["img_alt"])}">
        {paras}
        {checklist(ov["benefits"])}
      </div>

      <div class="detail__block reveal">
        <span class="eyebrow">Key Features</span>
        <h2>{e(d["features_heading"])}</h2>
        <div class="feat-grid">
          {"".join(f'<div class="feat"><span class="feat__ic">{icon(ic)}</span><div><h3>{e(h)}</h3><p>{e(p)}</p></div></div>' for ic, h, p in d["features"])}
        </div>
      </div>
"""
    if kind == "elv":
        u = d["uses"]
        cards = "".join(
            f'<article class="use"><span class="use__ic">{icon(ic)}</span><h3>{lab}</h3><p>{e(u[k])}</p></article>'
            for k, lab, ic in [("home", "Homes &amp; Villas", "i-home"), ("office", "Offices &amp; Shops", "i-office"), ("industrial", "Industrial Sites", "i-factory")])
        body += f"""
      <div class="detail__block reveal">
        <span class="eyebrow">Where It's Used</span>
        <h2>Built for Homes, Offices and Industry</h2>
        <div class="use-grid">{cards}</div>
      </div>
"""
    else:
        dl = d["deliver"]
        chips = "".join(f"<span>{e(t)}</span>" for t in d["tech"])
        body += f"""
      <div class="detail__block reveal">
        <span class="eyebrow">What We Deliver</span>
        <h2>{e(dl["heading"])}</h2>
        <div class="deliver">
          {checklist(dl["items"])}
          <div class="deliver__tech"><h4>Technologies we use</h4><div class="chips">{chips}</div></div>
        </div>
      </div>
"""
    if d.get("products"):
        pl = "".join(f'<a href="{url(R, "cat", c)}" class="prod-link">{icon(CAT_BY[c]["icon"])}<span><strong>{e(CAT_BY[c]["name"])}</strong><small>{e(CAT_BY[c]["short"])}</small></span>{icon("i-arrow", "prod-link__go")}</a>' for c in d["products"])
        body += f"""
      <div class="detail__block reveal">
        <span class="eyebrow">Related Products</span>
        <h2>Equipment We Supply &amp; Install</h2>
        <div class="prod-links">{pl}</div>
      </div>
"""
    body += f"""
      <div class="detail__block reveal">
        <span class="eyebrow">FAQs</span>
        <h2>Frequently Asked Questions</h2>
        <div class="faqs">{faqs(d["faqs"])}</div>
      </div>
    </div>
    {sidebar(kind, d["slug"])}
  </div>
</section>

<!-- ================= PROCESS ================= -->
<section class="process section section--alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">How We Work</span>
      <h2>{e(d.get("process_heading", "From First Call to Finished Project"))}</h2>
    </div>
    {steps(d.get("steps", DEFAULT_STEPS[kind]))}
  </div>
</section>

<!-- ================= INDUSTRIES ================= -->
<section class="section">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">Industries</span><h2>Who We Deliver This For</h2></div>
      <a href="{R}index.html#industries" class="btn btn--outline">All Industries {icon("i-arrow", "ic")}</a>
    </div>
    <div class="ind-grid ind-grid--4">
      {"".join(f'<a href="{url(R, "sol", s)}" class="ind reveal" style="background-image:url(' + chr(39) + R + "images/" + SOL_BY[s]["img"] + chr(39) + f')"><span class="ind__ic">{icon(SOL_BY[s]["icon"])}</span><h3>{e(SOL_BY[s]["name"])}</h3><p>{e(SOL_BY[s]["short"])}</p></a>' for s in d["industries"])}
    </div>
  </div>
</section>

<!-- ================= RELATED ================= -->
<section class="section section--alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Related Services</span>
      <h2>Often Installed Together</h2>
    </div>
    <div class="svc-grid svc-grid--3">
      {"".join(svc_card(url(R, k, s), (ELV_BY if k == "elv" else IT_BY)[s]["icon"], (ELV_BY if k == "elv" else IT_BY)[s]["name"], (ELV_BY if k == "elv" else IT_BY)[s]["short"] + ".") for k, s in d["related"])}
    </div>
  </div>
</section>

"""
    default_cta = f"Planning a {meta['name']}? Let's Talk." if kind == "elv" else f"Ready to Start Your {meta['name']} Project?"
    body += quote_cta(R, d.get("cta_heading", default_cta),
                      "Share your site details and our team will suggest the right setup, with a free survey and an itemised quotation within 24 hours.",
                      selected=meta["name"])
    return page(R, f"{meta['name']} | Adtrix Technology, Lucknow", d["meta"], kind, body)


# =================================================================== solution page
def solution_page(d):
    meta = SOL_BY[d["slug"]]
    body = page_hero(R, d["h1"], d["intro"], [("Home", f"{R}index.html"), ("Solutions", f"{R}index.html#industries"), (meta["name"], None)], meta["img"])
    ch = "".join(f'<article class="chal reveal"><span class="chal__ic">{icon("i-alert")}</span><h3>{e(h)}</h3><p>{e(p)}</p></article>' for h, p in d["challenges"])
    offers = "".join(f'<li><span>{icon(ic)}</span><div><h4>{e(h)}</h4><p>{e(p)}</p></div></li>' for ic, h, p in d["offers"])
    svcs = []
    for k, s in d["services"]:
        m = (ELV_BY if k == "elv" else IT_BY)[s]
        svcs.append(svc_card(url(R, k, s), m["icon"], m["name"], d["service_notes"].get(s, m["short"] + ".")))
    sites = "".join(f"<span>{e(t)}</span>" for t in d["sites"])
    others = "".join(f'<li><a href="{url(R, "sol", s["slug"])}">{icon(s["icon"])}{e(s["name"])}</a></li>' for s in SOLUTIONS if s["slug"] != d["slug"])
    body += f"""<!-- ================= INTRO ================= -->
<section class="section">
  <div class="container sol-intro">
    <div class="reveal">
      <span class="eyebrow">{e(meta["name"])} Solutions</span>
      <h2>{e(d["heading"])}</h2>
      <p class="lead">{e(d["lead"])}</p>
      {"".join(f"<p>{e(p)}</p>" for p in d["body"])}
      <h4 class="sol-intro__sub">Typical sites we work on</h4>
      <div class="area-chips">{sites}</div>
    </div>
    <div class="sol-intro__media reveal">
      <img src="{R}images/{d.get("img", meta["img"])}" alt="{e(d["img_alt"])}">
      <div class="sol-intro__badge"><span>{icon(meta["icon"])}</span><div><strong>{e(d["badge"][0])}</strong><small>{e(d["badge"][1])}</small></div></div>
    </div>
  </div>
</section>

<!-- ================= CHALLENGES ================= -->
<section class="section section--alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">The Challenges</span>
      <h2>{e(d["challenges_heading"])}</h2>
    </div>
    <div class="chal-grid">{ch}</div>
  </div>
</section>

<!-- ================= WHAT WE OFFER ================= -->
<section class="section section--dark offer">
  <div class="container offer__grid">
    <div class="reveal">
      <div class="section-head section-head--light offer__head">
        <span class="eyebrow eyebrow--light">What Adtrix Offers</span>
        <h2>{e(d["offer_heading"])}</h2>
        <p>{e(d["offer_text"])}</p>
      </div>
      <a href="{quote_url(R)}" class="btn btn--accent"{enq(title="Book a Free Site Survey")}>Request a Site Survey {icon("i-arrow", "ic")}</a>
    </div>
    <ul class="offer__list reveal">{offers}</ul>
  </div>
</section>

<!-- ================= SERVICES INVOLVED ================= -->
<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Services Involved</span>
      <h2>The Systems We Put to Work</h2>
      <p>Each one is designed, installed and supported by the same Adtrix team.</p>
    </div>
    <div class="svc-grid svc-grid--3">{"".join(svcs)}</div>
  </div>
</section>

<!-- ================= PROCESS + OTHER INDUSTRIES ================= -->
<section class="process section section--alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">How a Project Runs</span>
      <h2>Planned Around Your Operations</h2>
    </div>
    {steps(DEFAULT_STEPS["elv"])}
    <div class="other-ind reveal">
      <h4>Other industries we serve</h4>
      <ul>{others}</ul>
    </div>
  </div>
</section>

"""
    body += quote_cta(R, f"Let's Secure Your {d['cta_noun']}.",
                      "Tell us about your site and our team will plan a system around your operations, with a free survey and an itemised quotation.")
    return page(R, f"{meta['name']} Security & IT Solutions | Adtrix Technology", d["meta"], "solutions", body)
