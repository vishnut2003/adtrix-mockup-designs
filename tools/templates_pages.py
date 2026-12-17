"""Templates for products, contact, quote, legal and 404 pages."""
from urllib.parse import quote as urlq

from content.catalog import ELV, IT, PRODUCT_CATS, by_slug
from partials import (e, url, quote_url, enq, page, page_hero, quote_cta, service_options,
                      TEL, PHONE, WA, EMAIL, MAPS)
from templates import icon, checklist

CAT_BY = by_slug(PRODUCT_CATS)
TAB_LABEL = {"cctv": "CCTV Cameras", "nvr": "NVRs", "switch": "Switches", "dashcam": "Dashcams", "lock": "Smart Locks"}


def pvis(p, big=False):
    """Branded product visual (stands in until the client supplies product photos)."""
    c = CAT_BY[p["cat"]]
    return (f'<div class="pvis pvis--{p["cat"]}{" pvis--lg" if big else ""}">'
            f'<span class="pvis__ic">{icon(c["icon"])}</span>'
            f'<span class="pvis__badge">{e(p["badge"])}</span></div>')


def assure():
    items = [("i-award", "Genuine Products", "Original, branded equipment with valid invoices."),
             ("i-warranty", "Full Warranty", "Manufacturer warranty, supported locally by Adtrix."),
             ("i-wrench", "Expert Installation", "Neat installation and configuration by our own team."),
             ("i-headset", "AMC & Support", "Service visits and quick support after the sale.")]
    cards = "".join(f'<div class="assure__item"><span>{icon(ic)}</span><div><h4>{h}</h4><p>{p}</p></div></div>' for ic, h, p in items)
    return f'<div class="assure reveal">{cards}</div>'


def pcard(R, p):
    c = CAT_BY[p["cat"]]
    chips = "".join(f"<span>{e(t)}</span>" for t in p["chips"])
    return f"""<article class="pcard" data-cat="{p['cat']}">
        <a href="{url(R, 'prod', p['slug'])}" class="pcard__media">{pvis(p)}</a>
        <div class="pcard__body">
          <span class="pcard__cat">{e(c['name'])}</span>
          <h3><a href="{url(R, 'prod', p['slug'])}">{e(p['name'])}</a></h3>
          <p>{e(p['tagline'])}</p>
          <div class="chips">{chips}</div>
          <div class="pcard__actions">
            <a href="{url(R, 'prod', p['slug'])}" class="btn btn--outline btn--sm">View Details</a>
            <a href="{quote_url(R, c['name'], p['name'])}" class="btn btn--primary btn--sm"{enq(c['name'], p['name'], "Get the Best Price")}>Get Price</a>
          </div>
        </div>
      </article>"""


# =================================================================== catalogue
def catalogue(products):
    R = "../"
    tabs = ['<button class="pfilter is-active" data-cat="all">All Products <em>{}</em></button>'.format(len(products))]
    for c in PRODUCT_CATS:
        n = sum(1 for p in products if p["cat"] == c["slug"])
        tabs.append(f'<button class="pfilter" data-cat="{c["slug"]}">{icon(c["icon"])}{e(TAB_LABEL[c["slug"]])} <em>{n}</em></button>')
    cards = "\n      ".join(pcard(R, p) for p in products)
    body = page_hero(R, 'Security &amp; Networking <span class="hl">Products</span>',
                     "Genuine CCTV cameras, NVRs, switches, dashcams and smart locks, supplied, installed and supported by Adtrix.",
                     [("Home", f"{R}index.html"), ("Products", None)], "hero-cctv.jpg")
    body += f"""<!-- ================= CATALOGUE ================= -->
<section class="section">
  <div class="container">
    <div class="pfilters reveal" role="tablist" aria-label="Product categories">
      {"".join(tabs)}
    </div>
    <!-- PLACEHOLDER: product images, models and specs to be confirmed by the client -->
    <div class="pgrid" id="pgrid">
      {cards}
    </div>
    <p class="pgrid__note">Prices depend on model, quantity and installation. Click <strong>Get Price</strong> for a quick quotation.</p>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Why Buy From Adtrix</span>
      <h2>More Than Just a Product</h2>
      <p>Every product comes with expert advice, professional installation and local after-sales support.</p>
    </div>
    {assure()}
  </div>
</section>

"""
    body += quote_cta(R, "Need Help Choosing the Right Product?",
                      "Tell us about your site and our engineers will recommend the right cameras, recorder and accessories for your budget.")
    return page(R, "Products: CCTV Cameras, NVRs, PoE Switches & More | Adtrix Technology",
                "Buy genuine CCTV cameras (2 MP to 8 MP), NVRs (4 to 128 channel), PoE switches, car dashcams and smart door locks in Lucknow from Adtrix Technology, with installation.",
                "products", body)


# =================================================================== product detail
def product_page(p, products):
    R = "../"
    c = CAT_BY[p["cat"]]
    rows = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"])
    apps = "".join(f"<li>{icon('i-check')}{e(a[:1].upper() + a[1:])}</li>" for a in p["apps"])
    chips = "".join(f"<span>{e(t)}</span>" for t in p["chips"])
    same = [q for q in products if q["cat"] == p["cat"] and q["slug"] != p["slug"]]
    others = [q for q in products if q["cat"] != p["cat"]]
    related = (same + others)[:4]
    wa = WA + "?text=" + urlq(f"Hi Adtrix, I'm interested in the {p['name']}. Please share the price.")
    body = page_hero(R, e(p["name"]), e(p["tagline"]),
                     [("Home", f"{R}index.html"), ("Products", f"{R}products/index.html"), (c["name"], url(R, "cat", c["slug"])), (p["name"], None)],
                     "hero-cctv.jpg")
    body += f"""<!-- ================= PRODUCT ================= -->
<section class="section">
  <div class="container pd">
    <div class="pd__media reveal">
      {pvis(p, big=True)}
      <!-- PLACEHOLDER: replace with the client's product photo -->
    </div>
    <div class="pd__info reveal">
      <a href="{url(R, 'cat', c['slug'])}" class="pd__cat">{icon(c['icon'])}{e(c['name'])}</a>
      <h2>{e(p['name'])}</h2>
      <div class="chips">{chips}</div>
      <p class="lead">{e(p['desc'])}</p>
      {checklist(p['features'])}
      <div class="pd__actions">
        <a href="{quote_url(R, c['name'], p['name'])}" class="btn btn--primary"{enq(c['name'], p['name'], "Get the Best Price")}>Get Best Price {icon('i-arrow', 'ic')}</a>
        <a href="{wa}" class="btn btn--wa" target="_blank" rel="noopener">{icon('i-wa', 'ic')}Enquire on WhatsApp</a>
      </div>
      <a href="{TEL}" class="pd__call">{icon('i-phone')}<span><small>Prefer to talk?</small><strong>{PHONE}</strong></span></a>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container pd-specs">
    <div class="reveal">
      <span class="eyebrow">Specifications</span>
      <h2>Technical Details</h2>
      <table class="spec-table">{rows}</table>
      <p class="spec-note">Specifications are indicative and vary by brand and model. Our team will confirm exact specifications with your quotation.</p>
    </div>
    <aside class="pd-side reveal">
      <div class="side-card pd-apps">
        <h4>Ideal for</h4>
        <ul>{apps}</ul>
      </div>
      <div class="side-card pd-incl">
        <h4>Included with Adtrix</h4>
        <ul>
          <li>{icon('i-box')}Genuine product with invoice</li>
          <li>{icon('i-warranty')}Manufacturer warranty</li>
          <li>{icon('i-wrench')}Installation &amp; configuration</li>
          <li>{icon('i-headset')}After-sales support &amp; AMC</li>
        </ul>
      </div>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">You May Also Need</span><h2>Related Products</h2></div>
      <a href="{R}products/index.html" class="btn btn--outline">All Products {icon('i-arrow', 'ic')}</a>
    </div>
    <div class="pgrid pgrid--4">
      {"".join(pcard(R, q) for q in related)}
    </div>
  </div>
</section>

"""
    body += quote_cta(R, f"Get the Best Price on the {e(p['name'])}.",
                      "Share the quantity and your site details. We'll send an itemised quotation, including installation, within 24 hours.",
                      selected=c["name"])
    return page(R, f"{p['name']} | Adtrix Technology, Lucknow",
                f"{p['name']} available from Adtrix Technology, Lucknow. {p['tagline']} Genuine product with warranty and professional installation.",
                "products", body)


# =================================================================== contact
def contact_page():
    R = ""
    cards = [("i-phone", "Call Us", PHONE, TEL, "Mon – Sat, 9 AM – 7 PM"),
             ("i-wa", "WhatsApp", PHONE, WA, "Quick replies on chat"),
             ("i-mail", "Email Us", EMAIL, f"mailto:{EMAIL}", "We reply within 24 hours"),
             ("i-pin", "Visit Us", "Sector-O, Mansarover", MAPS, "Lucknow (U.P.) – 226012")]
    cinfo = "".join(f'<a href="{href}" class="cinfo{" cinfo--long" if len(v) > 22 else ""} reveal"{" target=\"_blank\" rel=\"noopener\"" if href.startswith("http") else ""}><span class="cinfo__ic">{icon(ic)}</span><h3>{h}</h3><strong>{v}</strong><small>{s}</small></a>'
                    for ic, h, v, href, s in cards)
    body = page_hero(R, 'Contact <span class="hl">Adtrix Technology</span>',
                     "Questions, site surveys, quotations or support: our team in Lucknow is ready to help.",
                     [("Home", "index.html"), ("Contact Us", None)], "auto-office.jpg")
    body += f"""<!-- ================= CONTACT CARDS ================= -->
<section class="section contact-top">
  <div class="container">
    <div class="cinfo-grid">{cinfo}</div>
  </div>
</section>

<!-- ================= FORM + MAP ================= -->
<section class="section section--alt">
  <div class="container contact-grid">
    <form class="qform qform--flat demo-form reveal">
      <span class="eyebrow">Send a Message</span>
      <h2>How Can We Help?</h2>
      <p class="qform__intro">Fill in the form and the right person from our team will get back to you, usually within a few hours.</p>
      <div class="qform__row">
        <label>Your Name<input type="text" placeholder="Full name" required></label>
        <label>Phone Number<input type="tel" placeholder="+91" required></label>
      </div>
      <div class="qform__row">
        <label>Email Address<input type="email" placeholder="you@company.com"></label>
        <label>Subject<select required>
          <option value="">Choose a topic</option>
          <option>New installation / quotation</option><option>Site survey request</option><option>Product enquiry</option>
          <option>Software / IT project</option><option>Service &amp; AMC support</option><option>Other</option>
        </select></label>
      </div>
      <label>Message<textarea rows="5" placeholder="Tell us a little about your requirement"></textarea></label>
      <button class="btn btn--primary" type="submit">Send Message {icon('i-arrow', 'ic')}</button>
      <p class="qform__ok">Thank you! Your message has been sent. We'll be in touch shortly. (Demo form)</p>
    </form>
    <div class="contact-side reveal">
      <div class="contact-map">
        <iframe title="Adtrix Technology office location, Sector-O Mansarover, Lucknow" src="https://maps.google.com/maps?q=Sector%20O%2C%20Mansarover%2C%20Lucknow%20226012&amp;z=14&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
      <div class="hours">
        <h4>{icon('i-clock')}Office Hours</h4>
        <ul>
          <li><span>Monday – Saturday</span><strong>9:00 AM – 7:00 PM</strong></li>
          <li><span>Sunday</span><strong>Closed</strong></li>
          <li><span>AMC emergency support</span><strong>On call</strong></li>
        </ul>
        <address>{icon('i-pin')}2/283 Sector-O, Mansarover, Lucknow (U.P.) – 226012</address>
        <a class="btn btn--outline btn--sm" href="{MAPS}" target="_blank" rel="noopener">Get Directions {icon('i-arrow', 'ic')}</a>
      </div>
    </div>
  </div>
</section>

<!-- ================= QUICK CTA ================= -->
<section class="section">
  <div class="container">
    <div class="cta-band reveal">
      <div>
        <h2>Need a Detailed Quotation?</h2>
        <p>Use our quote form to share your requirement, budget and timeline in one go.</p>
      </div>
      <a href="quote.html" class="btn btn--accent"{enq()}>Get a Free Quote {icon('i-arrow', 'ic')}</a>
    </div>
  </div>
</section>

"""
    return page(R, "Contact Us | Adtrix Technology, Lucknow",
                "Contact Adtrix Technology in Sector-O, Mansarover, Lucknow. Call +91 88896 42916, WhatsApp or email adtrixtechnology@gmail.com for CCTV, ELV and IT services.",
                "contact", body)


# =================================================================== quote
def quote_page():
    R = ""
    def opts(items):
        return "".join(f"<option>{e(i)}</option>" for i in items)
    body = page_hero(R, 'Get a <span class="hl">Free Quote</span>',
                     "Tell us what you need. We'll reply within 24 hours with honest advice and an itemised quotation, free of charge.",
                     [("Home", "index.html"), ("Get a Free Quote", None)], "quote.jpg")
    body += f"""<!-- ================= QUOTE FORM ================= -->
<section class="section section--alt">
  <div class="container quote-page">
    <form class="qform qform--flat qform--lg demo-form reveal" id="quoteForm">
      <fieldset>
        <legend><span>1</span>Your Details</legend>
        <div class="qform__row">
          <label>Full Name<input type="text" placeholder="Your name" required></label>
          <label>Phone Number<input type="tel" placeholder="+91" required></label>
        </div>
        <div class="qform__row">
          <label>Email Address<input type="email" placeholder="you@company.com"></label>
          <label>City<input type="text" placeholder="e.g. Lucknow" value=""></label>
        </div>
        <label><span>Company / Organisation <em>(optional)</em></span><input type="text" placeholder="Company, school, hospital or society name"></label>
      </fieldset>
      <fieldset>
        <legend><span>2</span>Your Requirement</legend>
        <div class="qform__row">
          <label>Service or Product<select name="service" required>
            <option value="">Select a service or product</option>
            {service_options()}
          </select></label>
          <label>Property Type<select required>
            <option value="">Select property type</option>
            {opts(["Home / Villa", "Apartment / Society", "Office", "Shop / Showroom", "School / College", "Hospital / Clinic", "Factory / Warehouse", "Other"])}
          </select></label>
        </div>
        <label><span>Specific Product or Model <em>(optional)</em></span><input type="text" name="product" placeholder="e.g. 4 MP IP Network Camera × 8"></label>
        <div class="qform__row">
          <label>Approximate Budget<select>
            <option value="">Select a budget range</option>
            {opts(["Under ₹25,000", "₹25,000 – ₹1 Lakh", "₹1 – 5 Lakh", "₹5 – 20 Lakh", "Above ₹20 Lakh", "Not sure yet"])}
          </select></label>
          <label>When do you need it?<select>
            <option value="">Select a timeline</option>
            {opts(["Immediately", "Within 2 weeks", "Within a month", "In 1 – 3 months", "Just exploring"])}
          </select></label>
        </div>
        <label>Tell Us More<textarea rows="5" placeholder="Number of cameras or users, site size, any special requirements..."></textarea></label>
        <div class="choice">
          <span class="choice__label">Preferred way to contact you</span>
          <label><input type="radio" name="via" checked><span>Phone call</span></label>
          <label><input type="radio" name="via"><span>WhatsApp</span></label>
          <label><input type="radio" name="via"><span>Email</span></label>
        </div>
        <label class="check"><input type="checkbox" checked> I'd like a free site survey</label>
      </fieldset>
      <button class="btn btn--primary btn--block" type="submit">Request My Free Quote {icon('i-arrow', 'ic')}</button>
      <p class="qform__ok">Thank you! Your request has been received. Our team will contact you within 24 hours. (Demo form)</p>
    </form>

    <aside class="quote-side reveal">
      <div class="side-card next-steps">
        <h4>What happens next?</h4>
        <ol>
          <li><span>1</span><div><strong>We call you</strong><p>Within 24 hours, to understand your requirement.</p></div></li>
          <li><span>2</span><div><strong>Free site survey</strong><p>Our engineer visits, if needed, at a time that suits you.</p></div></li>
          <li><span>3</span><div><strong>Itemised quotation</strong><p>Clear pricing for products, installation and support.</p></div></li>
        </ol>
      </div>
      <div class="side-card side-cta">
        <span class="side-cta__ic">{icon('i-headset')}</span>
        <h4>Prefer to talk?</h4>
        <p>Call or WhatsApp our team, Monday to Saturday, 9 AM to 7 PM.</p>
        <a href="{TEL}" class="side-cta__phone">{icon('i-phone')}{PHONE}</a>
        <a href="{WA}" class="btn btn--accent btn--block" target="_blank" rel="noopener">Chat on WhatsApp {icon('i-arrow', 'ic')}</a>
      </div>
      <ul class="quote-trust">
        <li>{icon('i-shield')}Your details are never shared</li>
        <li>{icon('i-rupee')}No-obligation, free quotation</li>
        <li>{icon('i-award')}Genuine products with warranty</li>
      </ul>
    </aside>
  </div>
</section>

"""
    return page(R, "Get a Free Quote | Adtrix Technology, Lucknow",
                "Request a free quotation from Adtrix Technology for CCTV, access control, fire alarms, networking, ELV systems, software development or security products.",
                "", body)


# =================================================================== legal
def legal_page(slug, title, intro, sections, desc):
    R = ""
    toc = "".join(f'<li><a href="#{sid}">{i}. {e(h)}</a></li>' for i, (sid, h, _) in enumerate(sections, 1))
    arts = ""
    for i, (sid, h, paras) in enumerate(sections, 1):
        inner = ""
        for p in paras:
            if isinstance(p, list):
                inner += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in p) + "</ul>"
            else:
                inner += f"<p>{e(p)}</p>"
        arts += f'<section id="{sid}"><h2><span>{i:02d}</span>{e(h)}</h2>{inner}</section>'
    body = page_hero(R, e(title), e(intro), [("Home", "index.html"), (title, None)], "about-banner.jpg")
    body += f"""<!-- PLACEHOLDER: legal text is a general template and must be reviewed by the client's legal adviser -->
<section class="section">
  <div class="container legal">
    <aside class="legal__toc">
      <div class="side-card side-nav">
        <h4>On this page</h4>
        <ol>{toc}</ol>
      </div>
    </aside>
    <article class="legal__body">
      <p class="legal__meta">{icon('i-calendar')}Last updated: 16 December 2026</p>
      {arts}
      <div class="legal__contact">
        <h3>Questions?</h3>
        <p>Contact Adtrix Technology Private Limited, 2/283 Sector-O, Mansarover, Lucknow (U.P.) – 226012 · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{TEL}">{PHONE}</a></p>
      </div>
    </article>
  </div>
</section>

"""
    return page(R, f"{title} | Adtrix Technology", desc, "", body)


# =================================================================== 404
def not_found_page():
    R = ""
    links = [(url(R, "elv", "cctv-surveillance"), "i-cctv", "CCTV Surveillance"), (url(R, "elv", "fire-detection-alarm"), "i-flame", "Fire Alarm Systems"),
             (url(R, "it", "erp-development"), "i-erp", "ERP Development"), (url(R, "it", "web-design-development"), "i-web", "Website Development"),
             ("products/index.html", "i-box", "All Products"), ("about.html", "i-users", "About Adtrix")]
    ql = "".join(f'<a href="{h}" class="nf__link">{icon(ic)}<span>{t}</span>{icon("i-arrow", "nf__go")}</a>' for h, ic, t in links)
    body = f"""<!-- ================= 404 ================= -->
<!-- Note: links are relative to the site root. Upload 404.html to the root folder of the web host. -->
<section class="nf">
  <div class="container nf__inner">
    <div class="nf__code" aria-hidden="true"><span>4</span><span class="nf__lens">{icon('i-cctv')}</span><span>4</span></div>
    <h1>This Page Is Out of Our Cameras' View</h1>
    <p>The page you're looking for may have moved or no longer exists. Let's get you back on track.</p>
    <div class="nf__btns">
      <a href="index.html" class="btn btn--primary">Back to Home {icon('i-arrow', 'ic')}</a>
      <a href="contact.html" class="btn btn--outline">Contact Us</a>
    </div>
    <div class="nf__links">
      <h4>Popular pages</h4>
      <div class="nf__grid">{ql}</div>
    </div>
  </div>
</section>

"""
    return page(R, "Page Not Found | Adtrix Technology", "The page you are looking for could not be found.", "", body)
