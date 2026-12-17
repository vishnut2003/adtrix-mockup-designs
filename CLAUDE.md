# CLAUDE.md — Adtrix Technology: Website Mockup Designs

## What this project is

We (Web Spider Solutions) are creating **page mockup designs** for a new website for our client, **Adtrix Technology Private Limited**. The mockups will be **shown to the client for approval** before any real website development starts.

So the priority is how the pages look and how convincing they are, not production code:
- Every page should look like a finished, polished website page that the client can review.
- Use realistic content (real company name, contact details, service names), not lorem ipsum, wherever possible.
- No backend, CMS, forms that submit, or build tooling is needed. Forms, sliders and menus only need to look and feel right.

## Client details

Source: [project-details/project.txt](project-details/project.txt), the single source of truth. Update that file first if any detail changes.

| Field | Value |
|---|---|
| Company name | ADTRIX TECHNOLOGY PRIVATE LIMITED (brand: **Adtrix Technology**) |
| Email | adtrixtechnology@gmail.com |
| Phone | 8889642916 |
| Address | 2/283 Sector-O, Mansarover, Lucknow (U.P.) – 226012 |
| Authorized person | Aditya Gupta |
| Director 1 | Aditya Gupta · 8303053934 · adityapvtgupta@gmail.com |
| Director 2 | Deepak Pandey · 6391122211 · deepakpanday148@gmail.com |

**Use on the public-facing mockups:** the company email, company phone and address (header, footer, contact page, CTAs). Show phone numbers as `+91 88896 42916`.
**Don't put on the public-facing mockups:** the directors' personal phone numbers and emails, unless the client asks for them. Director names can appear on an About / Team section.

## Reference website

**Reference site:** https://nstechservices.in

The client says **Adtrix Technology offers all the services that nstechservices.in offers.** So:
- Use the reference site's **service list** as Adtrix's service list: same services and categories, with the same scope.
- Use the reference site to understand the **page structure and sections** a site in this industry needs.
- **Do not copy** the reference site's text, logo, images, branding, colours or layout pixel for pixel. Write original copy for Adtrix and give Adtrix its own visual identity. The reference is for scope and structure, not a design to clone.
- Never show NS Tech Services' name, logo, contact details or client logos/testimonials on Adtrix pages.

### What the reference business is

The reference site belongs to "NS Technology". It is an **electronic security / ELV (extra-low-voltage) systems company that also offers IT development services**. Its main audience is **homes, businesses (offices) and industrial sites** across India. It also offers solutions for specific industries. Adtrix should be presented the same way: a combined **IT Development + Electronic Security Solutions** company, based in Lucknow, serving clients across India.

> Note: Quick Heal antivirus on the dev machine blocks nstechservices.in for local tools (curl, PowerShell). The content below was read through Apify's web-fetch on 16 Dec 2026. Use the same method if you need to re-check anything.

### Services: full list (Adtrix offers all of these)

These come from the reference site's navigation. The original page path is in brackets, as a guide for our own file names.

**Products ▾** (catalogue of products sold)
- CCTV Camera: 2 MP, 4 MP, 5 MP, 6 MP, 8 MP Network Cameras
- Network Video Recorder (NVR): 4 / 8 / 16 / 32 / 64 / 128 Channel
- Switches: 4 / 8 / 16 / 24 Port PoE Switch, Ethernet Switch
- Dashcam: Car
- Locks: Door Lock

**IT Development Services ▾**
- ERP Development: custom ERP that automates workflows and manages resources on one platform
- Web Design & Development: fast, responsive websites that grow your online presence
- Mobile App Development: custom Android and iOS apps
- Security Software Integration: brings CCTV, access control and alarms together on one platform with real-time alerts
- Digital Marketing: SEO, social media, PPC, content marketing

**ELV Services ▾**
- CCTV Surveillance System: HD video, remote monitoring, intelligent alerts
- Biometric Attendance & Access Control System
- Fire Detection & Alarm System
- Data Networking System
- EPABX & Intercom System
- Metal Detectors System: security screening for offices, schools, events
- Gate Automation System: secure, touchless entry
- IT Infrastructure & Server Management
- Public Address System: announcements, alerts, emergency notifications
- Video Door Phone System
- Interactive Display Panels: smart classrooms, meetings, presentations

**Solutions ▾** (industries served)
- Banking · Campus (education) · Healthcare · Industrial · Oil & Gas · Real Estate · Retail · Smart Traffic · Transport

**Automation offerings** (featured on the homepage): Smart & Secure Home Automation, Office Automation System, Industrial Automation System.

### Reference site layout

- **Top bar** (dark): office address, email, phone, hours (Mon–Sat 9AM–7PM), social icons (Facebook, X, LinkedIn, Instagram)
- **Header** (white): logo; nav **Home · About · Products ▾ · IT Development Services ▾ · ELV Services ▾ · Solutions ▾ · Contact**; "Admin Login" button. For Adtrix, use a "Get a Free Quote" CTA instead unless the client wants a login.
- **Homepage sections, in order:**
  1. Hero slider with 5 slides: CCTV & Security · Smart Security for Business · Innovative Solutions (AI/IoT/automation) · Fire Detection & Alarm · IT Solutions. Each slide has "Read More" and "Free Quote" buttons.
  2. Six numbered feature cards (01–06): Home Automation, Office Automation, Industrial Automation, ERP, Web & Mobile Apps, Security Software Integration
  3. About Us intro with an image and stats (Happy Clients, Projects Done), plus an "Explore More" button
  4. Our Services: a card grid of all 16 IT + ELV services, each with "Read More"
  5. Why Choose Us: expertise, end-to-end solutions, latest technology, customisation, pan-India presence, after-sales support, cost-effective pricing, certified team
  6. Get a Quote section (image + text + CTA)
  7. Testimonials slider
  8. Footer with copyright and Privacy Policy
- Other pages: About, Contact, Get a Quote, Privacy Policy, product listing (filtered by category / sub-category)
- The reference uses green accents on a dark/white base. Give Adtrix its own palette.
- **Write all copy fresh.** Don't reuse the reference site's text, stats, testimonials or the "12 years" claim. Use placeholder stats and testimonials that are clearly marked for the client to confirm.

## Pages to mock up

**Status (16 Dec 2026):** the client approved the **V1 "Corporate Light"** home page (`designs/v1/home/`). All pages below are now built from V1. V2 (`designs/v2/`) is kept for reference only. Client feedback is logged in `project-details/feedback.md`, and the items the client must confirm are listed in `project-details/placeholders.md`.

1. **Home**: hero with a clear headline and CTA, short about intro, services overview (all categories), why choose us / process, stats, industries or clients, testimonials, final CTA, footer
2. **About Us**: company story, mission and vision, directors (Aditya Gupta, Deepak Pandey), values, Lucknow presence
3. **Products**: catalogue page with category filters (CCTV Cameras, NVR, Switches, Dashcam, Locks) and product cards
4. **IT Development Services**: one detail page per service (5): ERP, Web, Mobile App, Security Software Integration, Digital Marketing
5. **ELV Services**: one detail page per service (11). Use a single shared template: overview, features, where it's used (home / office / industrial), process, FAQs, CTA
6. **Solutions**: one page per industry (9), from a shared template: challenges, what Adtrix offers that industry, the services involved, CTA
7. **Contact Us**: contact form (visual only), company phone, email, address, Google Map for Sector-O Mansarover, Lucknow, office hours
8. **Get a Free Quote**: enquiry form with service dropdown, budget, message
9. **Privacy Policy**: simple text layout
10. Extras added at the user's request: **Terms of Service**, a **404** page and **18 product detail pages**.

The header and footer must be the same on every page. The header holds the logo, the nav with a Services dropdown, and a CTA button. The footer holds the quick links, the services list, contact details and social icons.

## Design guidelines

- **Brand:** the client's logo is in use. The originals are in `temp/logos/`; the site copies are `images/logo-symbol.png` (header, next to the ADTRIX wordmark) and `images/logo-full.png` (footer, on a white card). The palette matches the logo: logo blue, steel silver and a sky-blue accent, set as CSS variables in `:root` of `style.css`.
- **Tone:** modern, professional, trustworthy security and technology company. Use imagery of CCTV, surveillance, networking and installation work. Aim the copy at Indian SMBs and businesses (Lucknow / U.P. first, pan-India second).
- **Consistency:** the same typography, spacing, button styles, card styles and section patterns on every page.
- **Responsive:** each page must look right on desktop (1440px), tablet (768px) and mobile (375px). The client may look at the mockups on their phone.
- **Imagery:** use royalty-free stock images (e.g. Unsplash), icons, or simple illustrations. No images taken from the reference site.
- **Copy:** original, specific and free of errors. Use real service names, never "Service 1".

## Technical approach

- Static **HTML + CSS** (plain, or Tailwind via CDN), with a little vanilla JS only for things like the mobile menu, dropdowns and sliders.
- Actual structure (site root = `designs/v1/home/`):
  ```
  index.html, about.html                 # hand-written page bodies
  contact.html, quote.html, privacy-policy.html, terms-of-service.html, 404.html
  elv-services/<slug>.html   (11)        # generated
  it-services/<slug>.html    (5)
  solutions/<slug>.html      (9)
  products/index.html + products/<slug>.html (18)
  css/style.css  js/main.js  images/
  ```
- **Generator:** run `python tools/build_site.py` to write every generated page. It also refreshes the shared header, footer and icon set inside the hand-written `index.html` and `about.html`.
  - Page copy lives in `tools/content/*.py`.
  - Menus and links come from `tools/content/catalog.py`.
  - Shared markup is in `tools/partials.py`; templates are in `tools/templates.py` and `tools/templates_pages.py`.
  - Edit the sources, not the generated HTML, then re-run the script.
- **Enquiry popup:** its markup is `enquiry_modal()` in `tools/partials.py`, added to every page through the footer. Behaviour is in `js/main.js`, styles in the "Enquiry popup" section of `style.css`. A button opens it if it has `data-enquiry` (in templates use `enq(service, product, title)`). Keep its `href` on `quote.html` as the no-JS fallback.
- **Checks:** `python tools/check_links.py` must report OK. It verifies every local link, anchor and icon.
- All links between pages must work when the files are opened locally or put on a simple static host, so the client can click through. Pages in subfolders use `../` paths.

## Workflow

1. Ask the client for their logo, brand colours, real stats and testimonials. Until they arrive, use clearly marked placeholders.
2. Design the **Home** page first and get it approved internally. It sets the visual system.
3. Build the other pages from the same system.
4. Review each page at desktop, tablet and mobile widths before sharing it.
5. Share the mockups with the client, then record their feedback and changes in `project-details/` (e.g. `feedback.md`).
