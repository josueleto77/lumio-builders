# -*- coding: utf-8 -*-
"""Lumio Builders static site generator (Roofing · Heating & Cooling · Solar & Battery).

  python3 build.py             production build  -> ./site   (indexable)
  python3 build.py --preview   preview build     -> ./site-preview (noindex everywhere,
                               preview banner, sample project layout)

Trust claims (rating, reviews, licenses, warranty, hours, response time) are shown
ONLY when filled in below with verified information. Empty = omitted from the site.
See OWNER-CHECKLIST.md for what is still needed.
"""
import html, json, os, re, shutil, sys, datetime
from content import PILLARS, CHILDREN, POSTS, REVIEWED
from projects import PROJECTS, SAMPLE_PROJECT

PREVIEW = "--preview" in sys.argv

CONFIG = {
    "name": "Lumio Builders",
    "domain": "https://www.lumiobuilders.com",
    "phone": "(774) 381-1273",
    "phone_e164": "+17743811273",
    "city": "Woburn", "region": "MA",
    # Towns currently listed on the live site. Owner to confirm (OWNER-CHECKLIST.md).
    "service_areas": ["Woburn", "Burlington", "Wilmington", "Winchester", "Reading", "Stoneham",
                      "Lexington", "Arlington", "Medford", "Melrose", "Wakefield", "Billerica"],
    "google_profile_url": "https://share.google/88RZ2T9Xj2z8traSF",
    # ---- leave empty until verified ----
    "email": "",                 # public email (mailbox must exist)
    "hours": [],                 # e.g. [("Mo-Fr", "08:00", "17:00")] matching Google Business Profile
    "google_rating": "",         # e.g. "5.0"  (as shown on the Google profile)
    "google_review_count": "",   # e.g. "12"
    "reviews": [],               # [{"text": "...", "author": "First L.", "service": "Roof replacement", "town": "Woburn"}]
    "licenses": [],              # [("Massachusetts Construction Supervisor License", "CS-000000"), ...]
    "insurance": "",             # e.g. "General liability and workers' compensation insurance"
    "warranty": "",              # e.g. "10-year workmanship warranty on roof replacements"
    "response_time": "",         # e.g. "We call back within one business day" (only if the team can meet it)
    "ga4_id": "",                # e.g. "G-XXXXXXX"  (add with a consent banner if required)
    # ---- hosting ----
    "host": "github-pages",      # "github-pages" or "netlify"
    "web3forms_key": "30ad603e-8e1f-4bb8-b869-b45c151d31e0",         # GitHub Pages only: public access key from web3forms.com (delivers to the owner's email)
    "gsc_verification": "",
}
C = CONFIG
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site-preview" if PREVIEW else ("docs" if CONFIG["host"] == "github-pages" else "site"))
TODAY = datetime.date.today().isoformat()
e = html.escape
SERVICES = ["Roofing", "Heating & Cooling", "Solar & Battery", "Roof + Solar", "Not sure yet"]


def loc_tokens(s):
    return (s.replace("{in_city}", f" in {C['city']}, {C['region']}").replace("{area}", C["city"])
             .replace("{reviewed}", REVIEWED))


def url(path):
    return C["domain"] + path


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", html.unescape(s))


# ------------------------------------------------------------------ icons
ICONS = {
    "roof": '<path d="M2 12 12 4l10 8"/><path d="M5 10v10h14V10"/><path d="M9 20v-5h6v5"/>',
    "hvac": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="10" cy="12" r="4"/><path d="M10 8v8M6 12h8M17 8v8"/>',
    "solar": '<path d="M4 14h16l-2 6H6z"/><path d="M8 14l-1 6M12 14v6M16 14l1 6M5 17h14"/><circle cx="12" cy="6" r="2.5"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "drag": '<path d="m9 7-5 5 5 5M15 7l5 5-5 5"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "back": '<path d="M19 12H5M11 18l-6-6 6-6"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "check": '<path d="M5 12l5 5L20 7"/>',
}


def ico(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def mark():
    return ('<svg viewBox="398 208 496 562" aria-hidden="true" focusable="false">'
            '<path fill="currentColor" d="M402 350 608 212V665H550V357L493 325V702H690L787 766H402Z"/>'
            '<path fill="#D9992B" d="M633 293 772 385V720L690 668V402L633 440Z"/><path fill="#D9992B" d="M796 432 890 498V766H846L796 735Z"/></svg>')


def brand():
    return (f'<a class="brand" href="/" aria-label="{e(C["name"])} home">{mark()}'
            '<span class="brand-text"><strong>LUMIO</strong><span>BUILDERS</span></span></a>')


def ext_link(href, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{e(href)}" target="_blank" rel="noopener">{label}<span class="visually-hidden"> (opens in a new tab)</span></a>'


# ------------------------------------------------------------------ data helpers
PILLAR = {p["key"]: p for p in PILLARS}
KIDS = {p["key"]: [c for c in CHILDREN if c["parent"] == p["key"]] for p in PILLARS}


def child_path(c):
    return f'/{PILLAR[c["parent"]]["slug"]}/{c["slug"]}/'


# Service photos: stock photos from Unsplash (free commercial license). They illustrate the services only,
# are labeled "Stock photo", and are never presented as Lumio jobs. Credits: /photo-credits/.
# AI-generated images (hero, before/after examples, house map) carry an "AI-generated" label.
PHOTOS = {
    "roof": {"src": "/img/svc-roofing.webp", "srcset": "/img/svc-roofing-480.webp 480w, /img/svc-roofing.webp 800w", "w": 800, "h": 600,
             "alt": "Aerial view of a house with a gray asphalt shingle roof", "tag": "Stock photo"},
    "hvac": {"src": "/img/svc-hvac.webp", "srcset": "/img/svc-hvac-480.webp 480w, /img/svc-hvac.webp 800w", "w": 800, "h": 600,
             "alt": "Ductless heat pump outdoor units mounted on a house wall", "tag": "Stock photo"},
    "solar": {"src": "/img/svc-solar.webp", "srcset": "/img/svc-solar-480.webp 480w, /img/svc-solar.webp 800w", "w": 800, "h": 600,
              "alt": "Solar panels on a shingle roof", "tag": "Stock photo"},
}
PHOTO_CREDITS = [
    ("Roofing service photo", "https://unsplash.com/photos/aerial-view-of-a-suburban-house-with-a-grey-roof--uvuU43FAwQ"),
    ("Heating & cooling service photo", "https://unsplash.com/photos/white-air-conditioning-units-on-wall-Vdp_tNcyUcE"),
    ("Solar service photo", "https://unsplash.com/photos/a-solar-panel-on-the-roof-of-a-house-U0ys6tX7UMU"),
    ("House exterior photo", "https://unsplash.com/photos/a-suburban-house-nestled-among-trees-on-a-grassy-hill-MG6Yfoa_H70"),
]


def figure(key, cls="", sizes="(min-width: 960px) 360px, 100vw", lazy=True, caption=""):
    p = PHOTOS[key]
    ss = f' srcset="{p["srcset"]}" sizes="{sizes}"' if p["srcset"] else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    tag = ""
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="media {cls}"><img src="{p["src"]}"{ss} alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}"{ld}>'
            f'{tag}{cap}</figure>')


# ------------------------------------------------------------------ head / header / footer
import hashlib
def asset(path):
    """Cache-busting URL: /assets/x.css?v=<content hash> so browsers never mix old and new files."""
    h = hashlib.sha1(open(os.path.join(ROOT, "src", path.lstrip("/")), "rb").read()).hexdigest()[:10]
    return f"{path}?v={h}"


def head(path, title, desc, schema, og_type="website", noindex=False, preload="", body_cls=""):
    title, desc = loc_tokens(title), loc_tokens(desc)
    full = title if (C["name"] in title or len(title) > 44) else f"{title} | {C['name']}"
    robots = "noindex, nofollow" if (PREVIEW or noindex) else "index, follow, max-image-preview:large"
    ga = ""
    if C["ga4_id"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["ga4_id"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{C["ga4_id"]}");</script>')
    gsc = f'<meta name="google-site-verification" content="{e(C["gsc_verification"])}">' if C["gsc_verification"] else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>' for s in schema)
    fonts = "https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Manrope:wght@700;800&display=swap"
    return f'''<!doctype html><html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{url(path)}">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{e(C["name"])}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(path)}"><meta property="og:image" content="{url("/img/og-image.png")}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{url("/img/og-image.png")}">
{gsc}<meta name="theme-color" content="#17191C">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/img/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
{preload}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="stylesheet" href="{asset("/assets/styles.css")}">{ga}{ld}</head><body{(' class="' + body_cls + '"') if body_cls else ""}>'''


SERVICES_NAV = [("Roofing", "/roofing/"), ("Heating & Cooling", "/hvac/"), ("Solar & Battery", "/solar/")]
NAV = [("Projects", "/projects/"), ("Financing", "/financing/"), ("About Us", "/about/"), ("Reviews", "/reviews/")]
FOOTER_LINKS = [("About us", "/about/"), ("Projects", "/projects/"), ("Financing", "/financing/"), ("Reviews", "/reviews/"),
                ("Guides", "/blog/"), ("Service areas", "/service-areas/"), ("Contact", "/contact/")]


def section_of(path):
    for _, href in SERVICES_NAV + NAV + [(None, "/blog/"), (None, "/service-areas/"), (None, "/contact/")]:
        if path.startswith(href):
            return href
    return ""


def header(path, has_form=True):
    cur = section_of(path)
    est = "#estimate" if has_form else "/contact/#estimate"

    def cur_attr(href):
        return ' aria-current="page"' if href == path else (' aria-current="true"' if href == cur else "")
    subs = "".join(f'<li><a href="{h}"{cur_attr(h)}>{e(l)}</a></li>' for l, h in SERVICES_NAV)
    in_svc = any(h == cur for _, h in SERVICES_NAV)
    services = (f'<li class="has-sub"><button class="sub-toggle" type="button" aria-expanded="false" aria-controls="nav-services"'
                f'{" data-current" if in_svc else ""}>Services{ico("chev")}</button>'
                f'<span class="sub-label" aria-hidden="true">Services</span><ul class="sub" id="nav-services">{subs}</ul></li>')
    primary = services + "".join(f'<li><a href="{h}"{cur_attr(h)}>{e(l)}</a></li>' for l, h in NAV)
    banner = ('<aside class="preview-banner" aria-label="Preview notice">Preview build: not the live site. Hidden from search engines.</aside>' if PREVIEW else "")
    return (f'{banner}<a class="skip-link" href="#main">Skip to content</a>'
            f'<header class="site-header" data-header><div class="wrap bar">{brand()}'
            f'<button class="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false">'
            f'<span class="i-open">{ico("menu")}</span><span class="i-close">{ico("close")}</span><span class="nav-toggle-label">Menu</span></button>'
            f'<nav class="nav" id="site-nav" aria-label="Main"><ul class="nav-list">{primary}</ul>'
            f'<a class="nav-phone" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}<span>{e(C["phone"])}</span></a>'
            f'<a class="btn btn--gold nav-cta" href="{est}">Free Estimate</a></nav></div></header>')


def footer(has_form=True):
    est = "#estimate" if has_form else "/contact/#estimate"
    cols = ""
    for p in PILLARS:
        items = f'<li><a href="/{p["slug"]}/">All {e(p["name"].lower())}</a></li>' + "".join(
            f'<li><a href="{child_path(c)}">{e(c["name"])}</a></li>' for c in KIDS[p["key"]])
        cols += f'<div><h2>{e(p["name"])}</h2><ul>{items}</ul></div>'
    hours = ""
    if C["hours"]:
        hours = "<li>" + " · ".join(f"{d} {o}–{c}" for d, o, c in C["hours"]) + "</li>"
    email = f'<li><a href="mailto:{e(C["email"])}">{e(C["email"])}</a></li>' if C["email"] else ""
    company = "".join(f'<li><a href="{h}">{e(l)}</a></li>' for l, h in FOOTER_LINKS)
    return (f'<footer class="site-footer"><div class="wrap"><div class="footer-grid"><div class="footer-about">{brand()}'
            f'<p>Roofing, heating &amp; cooling, and solar &amp; battery for {e(C["city"])}, {e(C["region"])} and nearby communities.</p>'
            f'<ul class="footer-contact"><li><a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}{e(C["phone"])}</a></li>{email}'
            f'<li>{ico("pin")}{e(C["city"])}, {e(C["region"])}</li>{hours}</ul>'
            f'<a class="btn btn--gold footer-cta" href="{est}">Get My Free Estimate</a></div>{cols}'
            f'<div><h2>Company</h2><ul>{company}</ul></div></div>'
            f'<div class="footer-bottom"><span>© {datetime.date.today().year} {e(C["name"])}, {e(C["city"])}, {e(C["region"])}. '
            f'Not affiliated with other companies that use the name “Lumio”.</span>'
            f'<span><a href="/privacy/">Privacy policy</a> · <a href="/photo-credits/">Photo credits</a> · <a href="/sitemap.xml">Sitemap</a></span></div></div></footer>'
            f'<nav class="action-bar" aria-label="Quick actions" data-action-bar><a class="btn btn--dark" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call Now</a>'
            f'<a class="btn btn--gold" href="{est}">Get Free Estimate</a></nav>'
            f'<script src="{asset("/assets/main.js")}" defer></script></body></html>')


# ------------------------------------------------------------------ estimate form: 3 steps (all steps visible without JavaScript)
def quote_form(page_path, preselect=""):
    def f(id_, label, inp, hint="", req=True):
        r = ' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="opt">(optional)</span>'
        h = f'<span class="hint" id="{id_}-hint">{hint}</span>' if hint else ""
        return f'<div class="field"><label for="{id_}">{label}{r}</label>{h}{inp}<span class="field-error" id="{id_}-error"></span></div>'
    if C["host"] == "netlify":
        open_tag = (f'<form id="estimate-form" class="form-card" name="estimate" method="post" action="/thank-you/" data-netlify="true" netlify-honeypot="website" '
                    f'novalidate data-quote-form data-success="/thank-you/" data-phone="{e(C["phone"])}" data-tel="{C["phone_e164"]}">'
                    '<input type="hidden" name="form-name" value="estimate">')
        trap = '<p class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></p>'
    else:  # GitHub Pages: Web3Forms delivers the submission by email
        ep = "https://api.web3forms.com/submit"
        open_tag = (f'<form id="estimate-form" class="form-card" name="estimate" method="post" action="{ep}" data-endpoint="{ep}" '
                    f'novalidate data-quote-form data-success="/thank-you/" data-phone="{e(C["phone"])}" data-tel="{C["phone_e164"]}">'
                    f'<input type="hidden" name="access_key" value="{e(C["web3forms_key"])}">'
                    '<input type="hidden" name="subject" value="New estimate request from lumiobuilders.com">'
                    '<input type="hidden" name="from_name" value="Lumio Builders website">')
        trap = '<p class="hp" aria-hidden="true"><label>Leave empty <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></p>'
    choices = "".join(f'<label class="choice" for="f-service-{i}"><input id="f-service-{i}" type="radio" name="service" value="{e(s)}"'
                      f'{" checked" if s == preselect else ""} required aria-describedby="f-service-error"><span>{e(s)}</span></label>' for i, s in enumerate(SERVICES))
    leg = lambda n, t: f'<legend><span class="step-n" aria-hidden="true">0{n}</span> {t}</legend>'
    return f'''{open_tag}<input type="hidden" name="page" value="{e(page_path)}"><input type="hidden" name="_started" value="">
{trap}
<div class="form-top"><p class="form-progress" data-progress>3 quick steps</p><p class="form-note"><span aria-hidden="true">*</span> Required</p></div>
<div class="error-summary" role="alert" tabindex="-1" hidden></div>
<fieldset class="step" data-step="1">{leg(1, 'What do you need? <span class="req" aria-hidden="true">*</span>')}
<div class="choices" id="f-service" role="radiogroup" aria-required="true">{choices}</div><span class="field-error" id="f-service-error"></span></fieldset>
<fieldset class="step" data-step="2">{leg(2, "Where is your home?")}
{f("f-zip", "ZIP code", '<input id="f-zip" name="zip" type="text" autocomplete="postal-code" inputmode="numeric" required pattern="[0-9]{5}" maxlength="5" aria-describedby="f-zip-error">')}</fieldset>
<fieldset class="step" data-step="3">{leg(3, "How can we reach you?")}
<div class="form-grid">
{f("f-name", "Name", '<input id="f-name" name="name" type="text" autocomplete="name" required minlength="2" aria-describedby="f-name-error">')}
{f("f-phone", "Phone", '<input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="f-phone-error">')}
</div>
{f("f-email", "Email", '<input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-email-error">', req=False)}
<div class="field field--check"><label class="check" for="f-consent"><input id="f-consent" name="consent" type="checkbox" value="yes" required aria-describedby="f-consent-error"><span>I agree that {e(C["name"])} may contact me about this request by phone, text or email. <span class="req" aria-hidden="true">*</span></span></label>
<span class="field-error" id="f-consent-error"></span></div>
<p class="fine">We use your details only to respond to this request. See our <a href="/privacy/">privacy policy</a>.</p></fieldset>
<div class="form-actions"><button class="btn btn--text" type="button" data-back hidden>{ico("back")}Back</button>
<a class="btn btn--dark" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call Now</a>
<button class="btn btn--gold" type="button" data-next hidden>Next{ico("arrow")}</button>
<button class="btn btn--gold" type="submit">Get Free Estimate</button></div>
<p class="form-status" role="status" aria-live="polite"></p></form>'''


def next_steps_list():
    s = [("We call you", "We call to ask a few questions about your home and the project."),
         ("Site visit", "We look at the roof, the heating and cooling system, or the electrical panel and roof for solar, depending on the job."),
         ("Written estimate", "You receive a written estimate with the scope, equipment or materials, and warranty terms."),
         ("You decide", "No pressure. Ask questions, compare quotes, and schedule the work when you are ready.")]
    if C["response_time"]:
        s[0] = ("We call you", e(C["response_time"]))
    return s


def estimate_section(page_path, preselect="", areas=False):
    steps = "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in next_steps_list())
    side = (f'<h2 id="estimate-title">Get My Free Estimate</h2><p>Three quick steps. It takes about a minute, and we confirm on screen when your request arrives.</p>'
            f'<h3>How it works</h3><ol class="next-list">{steps}</ol>'
            f'<p class="call-line">Prefer to talk? <a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call {e(C["phone"])}</a></p>')
    return (f'<section class="band band--estimate" id="estimate" aria-labelledby="estimate-title" tabindex="-1"><div class="wrap estimate-grid">'
            f'<div class="estimate-info">{side}</div>{quote_form(page_path, preselect)}</div></section>')


# ------------------------------------------------------------------ blocks
def crumbs_html(trail):
    items = "".join(f'<li><a href="{h}">{e(n)}</a></li>' for n, h in trail[:-1])
    items += f'<li><span aria-current="page">{e(trail[-1][0])}</span></li>'
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'


def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(h)} for i, (n, h) in enumerate(trail)]}


def actions(has_form=True):
    est = "#estimate" if has_form else "/contact/#estimate"
    return (f'<div class="actions"><a class="btn btn--gold" href="{est}">Get a Free Estimate</a>'
            f'<a class="btn btn--outline" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call {e(C["phone"])}</a></div>')


def page_hero(h1, lede, trail, has_form=True):
    return (f'<section class="page-hero"><div class="wrap">{crumbs_html(trail)}<h1>{loc_tokens(h1)}</h1>'
            f'<p class="lede">{loc_tokens(lede)}</p>{actions(has_form)}</div></section>')


def render_blocks(blocks):
    out = []
    for kind, val in blocks:
        if kind in ("ul", "ol"):
            out.append(f'<{kind}>' + "".join(f"<li>{loc_tokens(x)}</li>" for x in val) + f"</{kind}>")
        else:
            out.append(f"<{kind}>{loc_tokens(val)}</{kind}>")
    return "".join(out)


def faq_section(faqs, title="Common questions"):
    qa = "".join(f'<details><summary>{e(loc_tokens(q))}</summary><div class="answer"><p>{loc_tokens(a)}</p></div></details>' for q, a in faqs)
    return (f'<section class="band band--alt" aria-labelledby="faq-title"><div class="wrap narrow"><h2 id="faq-title">{title}</h2>'
            f'<div class="faq">{qa}</div></div></section>')


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(loc_tokens(q)), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(loc_tokens(a))}} for q, a in faqs]}


def area_served():
    return [{"@type": "City", "name": f"{a}, MA"} for a in C["service_areas"]]


def service_schema(name, desc, path, kind):
    return {"@context": "https://schema.org", "@type": "Service", "name": strip_tags(loc_tokens(name)), "serviceType": kind,
            "description": loc_tokens(desc), "url": url(path), "provider": {"@id": url("/#business")}, "areaServed": area_served()}


BA_PAIRS = {
    "roof": {"before": "/img/roof-before.webp", "after": "/img/roof-after.webp", "w": 618, "h": 824,
             "before_set": "/img/roof-before-360.webp 360w, /img/roof-before.webp 618w", "after_set": "/img/roof-after-360.webp 360w, /img/roof-after.webp 618w",
             "before_alt": "Before: worn roof prior to replacement", "after_alt": "After: new asphalt shingle roof",
             "label": "Roof replacement", "ai": False},
    "roof-wide": {"before": "/img/roof-before-wide.webp", "after": "/img/roof-after-wide.webp", "w": 618, "h": 464,
             "before_set": "/img/roof-before-wide-360.webp 360w, /img/roof-before-wide.webp 618w", "after_set": "/img/roof-after-wide-360.webp 360w, /img/roof-after-wide.webp 618w",
             "before_alt": "Before: worn roof prior to replacement", "after_alt": "After: new asphalt shingle roof",
             "label": "Roof replacement", "ai": False},
    "hvac": {"before": "/img/hvac-before-ai.webp", "after": "/img/hvac-ai.webp", "w": 960, "h": 720,
             "before_set": "/img/hvac-before-ai-480.webp 480w, /img/hvac-before-ai.webp 960w", "after_set": "/img/hvac-ai-480.webp 480w, /img/hvac-ai.webp 960w",
             "before_alt": "AI-generated example, before: an old window air conditioner on a house",
             "after_alt": "AI-generated example, after: a ductless heat pump outdoor unit on the same wall",
             "label": "Heat pump upgrade (AI-generated example)", "ai": True},
    "solar": {"before": "/img/solar-before-ai.webp", "after": "/img/solar-ai.webp", "w": 960, "h": 720,
              "before_set": "/img/solar-before-ai-480.webp 480w, /img/solar-before-ai.webp 960w", "after_set": "/img/solar-ai-480.webp 480w, /img/solar-ai.webp 960w",
              "before_alt": "AI-generated example, before: a house with a plain shingle roof",
              "after_alt": "AI-generated example, after: the same house with rooftop solar panels and a home battery",
              "label": "Solar + battery (AI-generated example)", "ai": True},
}


def ba_slider(key="roof", caption=True, sizes="(min-width: 960px) 420px, 100vw"):
    b = BA_PAIRS[key]
    cap = (f'<figcaption>{e(b["label"])}, before and after. Drag the handle or use the arrow keys to compare.</figcaption>' if caption else "")
    ai = ""
    return (f'<figure class="ba-figure"><div class="ba" style="--pos:50%;aspect-ratio:{b["w"]} / {b["h"]}">'
            f'<img class="ba-after" src="{b["after"]}" srcset="{b["after_set"]}" sizes="{sizes}" alt="{e(b["after_alt"])}" width="{b["w"]}" height="{b["h"]}" loading="lazy" decoding="async">'
            f'<img class="ba-before" src="{b["before"]}" srcset="{b["before_set"]}" sizes="{sizes}" alt="{e(b["before_alt"])}" width="{b["w"]}" height="{b["h"]}" loading="lazy" decoding="async">'
            f'<span class="ba-line" aria-hidden="true"></span><span class="ba-handle" aria-hidden="true">{ico("drag")}</span>'
            '<span class="ba-tag ba-tag--before" aria-hidden="true">Before</span><span class="ba-tag ba-tag--after" aria-hidden="true">After</span>'
            f'{ai}<input type="range" min="0" max="100" value="50" step="1" aria-label="{e(b["label"])}: amount of the before image shown" aria-valuetext="50% before"></div>'
            f'{cap}</figure>')


SHOWCASE = [
    {"id": "roof", "tab": "Roofing", "pair": "roof-wide", "title": "Roof replacement", "service": "Roofing",
     "facts": [("Scope", "Full roof replacement"), ("Material", "Asphalt shingles")], "note": ""},
    {"id": "hvac", "tab": "Heat pump", "pair": "hvac", "title": "Heat pump upgrade", "service": "Heating & Cooling",
     "facts": [("Scope", "Old window AC replaced with a ductless heat pump that heats and cools")],
     "note": "Illustrative example. AI-generated image, not a Lumio job."},
    {"id": "solar", "tab": "Solar + battery", "pair": "solar", "title": "Solar + battery", "service": "Solar & Battery",
     "facts": [("Scope", "Rooftop solar panels and a home battery")],
     "note": "Illustrative example. AI-generated image, not a Lumio job."},
]


def showcase():
    tabs, panels = "", ""
    for i, x in enumerate(SHOWCASE):
        sel = i == 0
        tabs += (f'<button class="tab" type="button" role="tab" id="tab-{x["id"]}" aria-controls="panel-{x["id"]}" '
                 f'aria-selected="{str(sel).lower()}"{"" if sel else " tabindex=" + chr(34) + "-1" + chr(34)}>{e(x["tab"])}</button>')
        facts = "".join(f"<div><dt>{a}</dt><dd>{e(b)}</dd></div>" for a, b in x["facts"])
        note = f'<p class="note">{e(x["note"])}</p>' if x["note"] else ""
        panels += (f'<div class="showcase-panel" role="tabpanel" id="panel-{x["id"]}" aria-labelledby="tab-{x["id"]}">'
                   f'<div class="showcase-media">{ba_slider(x["pair"], caption=False, sizes="(min-width: 960px) 700px, 100vw")}'
                   f'<div class="ba-buttons" role="group" aria-label="{e(x["title"])}: show">'
                   f'<button type="button" data-ba="100" aria-pressed="false">Before</button><button type="button" data-ba="0" aria-pressed="false">After</button></div></div>'
                   f'<div class="project-sheet"><h3>{e(x["title"])}</h3><dl class="facts facts--stack">{facts}</dl>{note}'
                   f'<a class="btn btn--gold" href="#estimate" data-service="{e(x["service"])}">Get a similar estimate</a></div></div>')
    return (f'<div class="showcase" data-tabs><div class="tabs" role="tablist" aria-label="Choose a before and after example">{tabs}</div>'
            f'{panels}</div>')


CARD_COPY = {"roofing": ("Protect Your Home", "Roof Replacement & Repair", "Explore Roofing"),
             "hvac": ("Comfort in Every Season", "Smart Heat Pump Systems", "Explore HVAC"),
             "solar": ("Power Your Future", "Solar Panels & Storage", "Explore Solar")}


def service_cards():
    out = ""
    for p in PILLARS:
        tagline, sub, more = CARD_COPY[p["key"]]
        ph = PHOTOS[p["photo"]]
        out += (f'<li class="svc-card"><a class="svc-link" href="/{p["slug"]}/"><div class="svc-media">'
                f'<img src="{ph["src"]}" srcset="{ph["srcset"]}" sizes="(min-width: 960px) 370px, (min-width: 640px) 50vw, 100vw" alt="{e(ph["alt"])}" '
                f'width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async"></div>'
                f'<div class="svc-body"><h3>{e(p["name"])}</h3><p class="svc-tagline">{tagline}</p><p class="svc-sub">{sub}</p>'
                f'<span class="svc-more">{more}{ico("arrow")}</span></div></a></li>')
    return f'<ul class="svc-cards">{out}</ul>'


def post_card(p):
    d = datetime.date.fromisoformat(p["date"]).strftime("%B %-d, %Y")
    return (f'<article class="post-card"><span class="post-cat">{e(PILLAR[p["cat"]]["name"])}</span><h3><a href="/blog/{p["slug"]}/">{e(p["title"])}</a></h3>'
            f'<p>{e(loc_tokens(p["desc"]))}</p><time datetime="{p["date"]}">{d}</time></article>')


def related_posts(cat=None, exclude=None, n=3):
    posts = [p for p in POSTS if (cat is None or p["cat"] == cat) and p["slug"] != exclude][:n]
    return f'<div class="posts">{"".join(post_card(p) for p in posts)}</div>' if posts else ""


def guides_band(cat, exclude=None, title="Homeowner guides"):
    rp = related_posts(cat, exclude)
    if not rp:
        return ""
    return (f'<section class="band" aria-labelledby="guides-title"><div class="wrap"><div class="section-head section-head--row">'
            f'<h2 id="guides-title">{title}</h2><a href="/blog/">All guides {ico("arrow")}</a></div>{rp}</div></section>')


# ------------------------------------------------------------------ trust (verified-only)
def reviews_block(compact=False):
    gp = C["google_profile_url"]
    parts = []
    if C["google_rating"] and C["google_review_count"]:
        parts.append(f'<p class="rating"><strong>{e(C["google_rating"])}</strong> out of 5 on Google from {e(C["google_review_count"])} reviews</p>')
    for r in C["reviews"][: (2 if compact else 12)]:
        meta = ", ".join(x for x in [r.get("service", ""), r.get("town", "")] if x)
        parts.append(f'<blockquote class="quote"><p>“{e(r["text"])}”</p><footer>— {e(r["author"])}{(", " + e(meta)) if meta else ""}, '
                     f'{ext_link(gp, "Google review")}</footer></blockquote>')
    if not parts:
        parts.append('<p>Read what homeowners have written about us on our Google Business Profile.</p>')
    parts.append(f'<p>{ext_link(gp, "Read our reviews on Google " + ico("ext"), "text-link")}</p>')
    return "".join(parts)


def credentials_strip():
    items = [("pin", f'Based in {e(C["city"])}, {e(C["region"])}', f'Serving {len(C["service_areas"])} nearby communities'),
             ("doc", "Free written estimates", "Scope, materials and warranty terms in writing"),
             ("link", "Mass Save Installer Partner", "Heat pump projects with Mass Save rebates")]
    if C["google_rating"] and C["google_review_count"]:
        items.insert(0, ("star", f'{e(C["google_rating"])} on Google', f'From {e(C["google_review_count"])} reviews'))
    if C["licenses"]:
        k, v = C["licenses"][0]
        items.append(("shield", "Licensed", f"{e(k)} {e(v)}"))
    if C["insurance"]:
        items.append(("shield", "Insured", e(C["insurance"])))
    if C["warranty"]:
        items.append(("shield", "Warranty", e(C["warranty"])))
    lis = "".join(f'<li>{ico(i)}<div><strong>{a}</strong><span>{b}</span></div></li>' for i, a, b in items)
    return f'<section class="creds" aria-label="Credentials"><div class="wrap"><ul class="creds-list">{lis}</ul></div></section>'


HOTSPOTS = [
    ("solar", "Solar panels", 36, 22, "Make your own electricity on your roof and buy less from the grid.", "/solar/solar-panel-installation/", "Solar panel installation"),
    ("battery", "Home battery", 86.5, 74, "Store solar power for later and, when set up for backup, keep essentials running in an outage.", "/solar/solar-battery-storage/", "Battery storage"),
    ("roof", "Roof", 76, 46, "A sound roof protects everything under it, and it should be ready before solar goes on.", "/roofing/", "Roofing"),
    ("hvac", "Heat pump", 48.8, 56, "One system for efficient heating and cooling. Eligible homes can apply for Mass Save rebates.", "/hvac/heat-pumps/", "Heat pumps"),
]


def house_section():
    dots = "".join(f'<button class="hotspot" type="button" style="left:{x}%;top:{y}%" data-hotspot="{k}" aria-controls="hs-{k}" aria-pressed="false" hidden>'
                   f'<span aria-hidden="true">{i + 1}</span><span class="visually-hidden">{e(t)}</span></button>'
                   for i, (k, t, x, y, *_rest) in enumerate(HOTSPOTS))
    items = "".join(f'<li class="house-item" id="hs-{k}" tabindex="-1"><span class="house-n" aria-hidden="true">{i + 1}</span><div><h3>{e(t)}</h3>'
                    f'<p>{e(d)}</p><a class="text-link" href="{h}">{e(lnk)}{ico("arrow")}</a></div></li>'
                    for i, (k, t, x, y, d, h, lnk) in enumerate(HOTSPOTS))
    return (f'<section class="band" aria-labelledby="house-title"><div class="wrap"><div class="section-head"><h2 id="house-title">One home, every upgrade</h2>'
            f'<p class="muted">Select a number on the house, or read the list, to see what each upgrade does.</p></div>'
            f'<div class="house"><div class="house-media"><img src="/img/house-map.webp" srcset="/img/house-map-640.webp 640w, /img/house-map.webp 1200w" '
            f'sizes="(min-width: 1024px) 680px, 100vw" alt="Illustration of a two-story home with rooftop solar panels, a heat pump outdoor unit and a battery on the garage wall" '
            f'width="1200" height="900" loading="lazy" decoding="async">{dots}</div>'
            f'<ol class="house-list">{items}</ol></div></div></section>')


def projects_section(home=True):
    head_ = (f'<div class="section-head section-head--row"><h2 id="projects-title">Before &amp; after</h2>'
             f'<a href="/projects/">All projects {ico("arrow")}</a></div>') if home else '<h2 id="projects-title" class="visually-hidden">Before and after</h2>'
    return (f'<section class="band band--alt" id="projects" aria-labelledby="projects-title" tabindex="-1"><div class="wrap">{head_}'
            f'{showcase()}</div></section>')


def financing_band():
    items = [("Mass Save® Rebates", "Rebates for eligible heat pump projects, set by Mass Save and based on the installation and equipment size.",
              "/hvac/mass-save-rebates/", "How the rebates work"),
             ("Financing Options", "The Mass Save HEAT Loan offers 0% financing for eligible upgrades, subject to lender approval.",
              "/financing/#heat-loan", "About the HEAT Loan"),
             ("Solar Incentives", "State programs, net metering and tax credits, with links to the official terms.",
              "/solar/smart-incentives/", "Solar incentives")]
    lis = "".join(f'<li><h3>{a}</h3><p>{b}</p><a class="text-link" href="{h}">{c}{ico("arrow")}</a></li>' for a, b, h, c in items)
    return (f'<section class="band band--dark" aria-labelledby="fin-title"><div class="wrap"><h2 id="fin-title">Making Home Improvements More Affordable</h2>'
            f'<ul class="fin-grid">{lis}</ul><div class="fin-foot"><a class="btn btn--gold" href="/financing/">Check My Eligibility</a>'
            f'<p class="fine">Eligibility, amounts and rates are set by each program and can change. We link to the official source for each one.</p></div></div></section>')


def why_section():
    pts = [("Based in " + e(C["city"]) + ".", "We work in " + e(C["city"]) + " and nearby communities."),
           ("One team for roof, heat pump and solar.", "These systems meet on the roof and at the electrical panel, so we plan them together."),
           ("We inspect before we recommend.", "And we tell you when a repair is enough."),
           ("Everything in writing.", "Written estimates with the scope, materials or equipment, and warranty terms.")]
    lis = "".join(f"<li>{ico('check')}<div><strong>{a}</strong> {b}</div></li>" for a, b in pts)
    return (f'<section class="band" aria-labelledby="why-title"><div class="wrap why"><figure class="media media--side why-media">'
            f'<img src="/img/exterior.webp" srcset="/img/exterior-560.webp 560w, /img/exterior.webp 1000w" sizes="(min-width: 960px) 520px, 100vw" '
            f'alt="Single-story house with a brown shingle roof surrounded by trees" width="1000" height="750" loading="lazy" decoding="async">'
            f'</figure><div><p class="eyebrow">Why choose Lumio</p><h2 id="why-title">Local People. Exceptional Work.</h2>'
            f'<ul class="why-list">{lis}</ul><a class="text-link" href="/about/">About us{ico("arrow")}</a></div></div></section>')


def reviews_section():
    return (f'<section class="band band--alt" aria-labelledby="rev-title"><div class="wrap narrow"><h2 id="rev-title">Google reviews</h2>'
            f'{reviews_block()}</div></section>')


def steps_section():
    lis = "".join(f'<li><span class="step-num" aria-hidden="true">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(next_steps_list()))
    return (f'<section class="band" aria-labelledby="steps-title"><div class="wrap"><h2 id="steps-title">How It Works</h2>'
            f'<ol class="steps">{lis}</ol></div></section>')


def areas_section():
    towns = "".join(f"<li>{e(t)}</li>" for t in C["service_areas"])
    return (f'<section class="band band--alt" aria-labelledby="areas-title"><div class="wrap areas"><div><h2 id="areas-title">Areas we serve</h2>'
            f'<p>Based in {e(C["city"])}, we work in {e(C["city"])} and nearby communities:</p><ul class="chips">{towns}</ul>'
            f'<p>Not on the list? Call or send the form and we will tell you whether we can help.</p>'
            f'<a class="text-link" href="/service-areas/">Service areas{ico("arrow")}</a></div>'
            f'<div class="map"><iframe title="Map of {e(C["city"])}, {e(C["region"])}" src="https://maps.google.com/maps?q={e(C["city"])}%2C%20{e(C["region"])}&amp;z=11&amp;output=embed" '
            f'loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>')


# ------------------------------------------------------------------ business schema (verified facts only)
def business_schema():
    s = {"@context": "https://schema.org", "@type": ["HomeAndConstructionBusiness", "RoofingContractor", "HVACBusiness"],
         "@id": url("/#business"), "name": C["name"], "url": url("/"), "logo": url("/img/logo.png"), "image": url("/img/og-image.png"),
         "telephone": C["phone_e164"], "priceRange": "Free estimates",
         "geo": {"@type": "GeoCoordinates", "latitude": 42.4793, "longitude": -71.1523},
         "address": {"@type": "PostalAddress", "addressLocality": C["city"], "addressRegion": C["region"], "addressCountry": "US"},
         "areaServed": area_served(),
         "description": f"Roofing, heating & cooling, and solar & battery installation in {C['city']}, {C['region']} and nearby communities.",
         "knowsAbout": ["Roof replacement", "Roof repair", "Heat pumps", "Ductless mini-splits", "Mass Save heat pump rebates", "Solar panel installation", "Battery storage"]}
    if C["google_profile_url"]:
        s["sameAs"] = [C["google_profile_url"]]
    if C["email"]:
        s["email"] = C["email"]
    if C["hours"]:
        days = {"Mo": "Monday", "Tu": "Tuesday", "We": "Wednesday", "Th": "Thursday", "Fr": "Friday", "Sa": "Saturday", "Su": "Sunday"}
        keys = list(days)
        spec = []
        for span, o, c in C["hours"]:
            a, b = (span.split("-") + [span])[:2]
            spec.append({"@type": "OpeningHoursSpecification", "dayOfWeek": [days[k] for k in keys[keys.index(a): keys.index(b) + 1]], "opens": o, "closes": c})
        s["openingHoursSpecification"] = spec
    if C["licenses"]:
        s["hasCredential"] = [{"@type": "EducationalOccupationalCredential", "credentialCategory": "license", "name": f"{k} {v}"} for k, v in C["licenses"]]
    return s


# ------------------------------------------------------------------ pages
PAGES = []   # (path, lastmod)


def write(path, html_, lastmod=TODAY, sitemap=True):
    dest = os.path.join(OUT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    html_ = re.sub(r">\s*\n\s*<", "><", html_)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(html_)
    if sitemap:
        PAGES.append((path, lastmod))


def page(path, title, desc, hero_html, body, schema=(), trail=None, preselect="", og_type="website", lastmod=TODAY,
         areas=False, noindex=False, sitemap=True, preload="", body_cls=""):
    sch = list(schema) + ([crumbs_schema(trail)] if trail else [])
    html_ = (head(path, title, desc, sch, og_type=og_type, noindex=noindex, preload=preload, body_cls=body_cls) + header(path) + '<main id="main">'
             + hero_html + body + estimate_section(path, preselect, areas) + "</main>" + footer())
    write(path, html_, lastmod, sitemap=sitemap and not noindex)


def build_home():
    hero = (f'<section class="hero" aria-labelledby="hero-title"><picture class="hero-bg">'
            f'<img src="/img/hero-home-1280.webp" srcset="/img/hero-home-960.webp 960w, /img/hero-home-1280.webp 1280w, /img/hero-home.webp 1672w" sizes="100vw" '
            f'alt="AI-generated illustration of a white colonial home with black solar panels on the roof" width="1672" height="941" fetchpriority="high" decoding="async"></picture>'
            f'<div class="wrap hero-inner"><h1 id="hero-title"><span class="hero-kicker">Roofing, Heat Pumps &amp; Solar in {e(C["city"])}, {e(C["region"])}</span>'
            f'Upgrade Your Home. <span>Elevate Your Comfort.</span></h1>'
            f'<p class="lede">Roofing, heat pumps and solar for Massachusetts homeowners.</p>'
            f'<div class="actions"><a class="btn btn--gold btn--lg" href="#estimate">Get My Free Estimate</a>'
            f'<a class="btn btn--ghost btn--lg" href="#projects">Explore Our Projects{ico("arrow")}</a></div></div>'
            f'</section>')
    services = (f'<section class="band" aria-labelledby="svc-title"><div class="wrap"><div class="section-head"><p class="eyebrow">Our services</p>'
                f'<h2 id="svc-title">Three ways to upgrade your home</h2></div>{service_cards()}</div></section>')
    real = [p for p in PROJECTS if p.get("featured")][:3] or PROJECTS[:3]
    recent = (f'<section class="band" aria-labelledby="recent-title"><div class="wrap"><h2 id="recent-title">Recent work</h2>'
              f'<ul class="cards cards--3">{"".join(project_card(p) for p in real)}</ul></div></section>') if real else ""
    body = (credentials_strip() + services + house_section() + projects_section() + recent + financing_band() + why_section()
            + reviews_section() + steps_section() + guides_band(None) + areas_section())
    schema = [business_schema(), {"@context": "https://schema.org", "@type": "WebSite", "@id": url("/#website"), "url": url("/"), "name": C["name"],
                                  "publisher": {"@id": url("/#business")}, "inLanguage": "en-US"}]
    page("/", "Roofing, HVAC & Solar in Woburn, MA | Lumio Builders",
         "Roof replacement, heat pump installation, and solar with battery backup for Woburn, MA and nearby communities. Request a free estimate or call (774) 381-1273.",
         hero, body, schema, body_cls="is-home",
         preload='<link rel="preload" as="image" imagesrcset="/img/hero-home-960.webp 960w, /img/hero-home-1280.webp 1280w, /img/hero-home.webp 1672w" imagesizes="100vw" fetchpriority="high">')


def side_card(p, current=None):
    sib = "".join(f'<li><a href="{child_path(s)}"' + (' aria-current="page"' if s is current else "") + f'>{e(s["name"])}</a></li>' for s in KIDS[p["key"]])
    others = "".join(f'<li><a href="/{o["slug"]}/">{e(o["name"])}</a></li>' for o in PILLARS if o is not p)
    return (f'<div class="side-card"><h2>{e(p["name"])}</h2><ul><li><a href="/{p["slug"]}/"' + (' aria-current="page"' if current is None else "")
            + f'>Overview</a></li>{sib}</ul><h2>Other services</h2><ul>{others}</ul>'
            f'<a class="btn btn--gold btn--block" href="#estimate">Get a Free Estimate</a></div>')


def projects_for(pillar_key):
    return [x for x in PROJECTS if x["service"] == pillar_key]


def related_projects_band(pillar_key):
    pr = projects_for(pillar_key)
    if not pr:
        return ""
    return (f'<section class="band" aria-labelledby="rp-title"><div class="wrap"><h2 id="rp-title">Related projects</h2>'
            f'<ul class="cards cards--3">{"".join(project_card(x) for x in pr[:3])}</ul></div></section>')


def build_pillar(p):
    path = f'/{p["slug"]}/'
    trail = [("Home", "/"), (p["name"], path)]
    media = ba_slider({"roofing": "roof", "hvac": "hvac", "solar": "solar"}.get(p["key"], "roof"), sizes="(min-width: 960px) 340px, 100vw")
    kids = "".join(f'<li class="card card--text"><a class="card-link" href="{child_path(c)}"><div class="card-body"><h3>{e(c["name"])}</h3>'
                   f'<p>{e(loc_tokens(c["lede"]))}</p><span class="more">Learn more {ico("arrow")}</span></div></a></li>' for c in KIDS[p["key"]])
    body = (f'<section class="band" aria-labelledby="svc-list-title"><div class="wrap"><h2 id="svc-list-title">{e(p["name"])} services</h2><ul class="cards cards--{min(len(KIDS[p["key"]]), 4)}">{kids}</ul></div></section>'
            f'<section class="band band--alt"><div class="wrap article-grid"><div class="prose">{render_blocks(p["body"])}</div>'
            f'<div class="aside">{media}</div></div></section>'
            + related_projects_band(p["key"]) + faq_section(p["faqs"], f'{e(p["name"])} questions') + guides_band(p["key"], title=f'{e(p["name"])} guides'))
    schema = [service_schema(p["name"], p["desc"], path, p["name"]), faq_schema(p["faqs"])]
    page(path, p["title"], p["desc"], page_hero(p["h1"], p["lede"], trail), body, schema, trail, preselect=p["service"])


def build_child(c):
    p = PILLAR[c["parent"]]
    path = child_path(c)
    trail = [("Home", "/"), (p["name"], f'/{p["slug"]}/'), (c["name"], path)]
    media = ""
    if not c.get("incentive"):
        media = ba_slider() if c["photo"] == "roof" else figure(c["photo"], "media--side", "(min-width: 960px) 340px, 100vw")
    body = (f'<section class="band"><div class="wrap article-grid"><div class="prose">{render_blocks(c["body"])}</div>'
            f'<div class="aside">{media}{side_card(p, c)}</div></div></section>'
            + related_projects_band(p["key"]) + faq_section(c["faqs"]) + guides_band(p["key"]))
    schema = [service_schema(c["name"], c["desc"], path, p["name"]), faq_schema(c["faqs"])]
    page(path, c["title"], c["desc"], page_hero(c["h1"], c["lede"], trail), body, schema, trail, preselect=c["service"])


def build_blog():
    cats = "".join(f'<section class="band{" band--alt" if i % 2 else ""}" aria-labelledby="cat-{p["key"]}"><div class="wrap"><div class="section-head section-head--row">'
                   f'<h2 id="cat-{p["key"]}">{e(p["name"])}</h2><a href="/{p["slug"]}/">{e(p["name"])} services {ico("arrow")}</a></div>'
                   f'<div class="posts">{"".join(post_card(x) for x in POSTS if x["cat"] == p["key"])}</div></div></section>'
                   for i, p in enumerate(PILLARS))
    trail = [("Home", "/"), ("Guides", "/blog/")]
    schema = [{"@context": "https://schema.org", "@type": "Blog", "name": f'{C["name"]} homeowner guides', "url": url("/blog/"), "publisher": {"@id": url("/#business")},
               "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "url": url(f'/blog/{x["slug"]}/'), "datePublished": x["date"]} for x in POSTS]}]
    page("/blog/", "Homeowner Guides: Roofing, Heat Pumps & Solar",
         "Plain-English guides on roof repair vs. replacement, heat pumps, Mass Save, solar and battery storage for Massachusetts homeowners.",
         page_hero("Homeowner guides", "Plain-English answers about roofs, heat pumps, solar and batteries. Each guide links to the matching service.", trail),
         cats, schema, trail)
    for x in POSTS:
        path = f'/blog/{x["slug"]}/'
        p = PILLAR[x["cat"]]
        d = datetime.date.fromisoformat(x["date"]).strftime("%B %-d, %Y")
        t = [("Home", "/"), ("Guides", "/blog/"), (x["title"], path)]
        art = (f'<section class="band"><div class="wrap article-grid"><article class="prose article"><p class="byline">{e(C["name"])} · <time datetime="{x["date"]}">{d}</time></p>'
               f'{render_blocks(x["body"])}<div class="next-box"><h2>Ready for an estimate?</h2><p>See <a href="/{p["slug"]}/">{e(p["name"].lower())} services</a> or request a free estimate below.</p></div>'
               f'<p class="disclaimer">General information only, not professional, legal or tax advice.</p></article>'
               f'<div class="aside">{side_card(p)}</div></div></section>' + guides_band(x["cat"], x["slug"], "Related guides"))
        schema = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": x["title"], "description": loc_tokens(x["desc"]),
                   "datePublished": x["date"], "dateModified": x["date"], "mainEntityOfPage": url(path), "image": url("/img/og-image.png"),
                   "author": {"@type": "Organization", "name": C["name"], "url": url("/about/")}, "publisher": {"@id": url("/#business")}, "inLanguage": "en-US"}]
        page(path, x["title"], x["desc"], page_hero(e(x["title"]), x["lede"], t), art, schema, t, preselect=p["service"], og_type="article", lastmod=x["date"])


# ------------------------------------------------------------------ projects
def project_card(x):
    ph = x["photos"][0]
    tag = ""
    return (f'<li class="card"><a class="card-link" href="/projects/{x["slug"]}/"><figure class="media"><img src="{ph["src"]}" alt="{e(ph["alt"])}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async">{tag}</figure>'
            f'<div class="card-body"><span class="post-cat">{e(PILLAR[x["service"]]["name"])} · {e(x["town"])}, MA</span><h3>{e(x["title"])}</h3>'
            f'<p>{e(x["summary"])}</p><span class="more">View project {ico("arrow")}</span></div></a></li>')


def project_page(x, sample=False):
    path = f'/projects/{x["slug"]}/'
    p = PILLAR[x["service"]]
    trail = [("Home", "/"), ("Projects", "/projects/"), (x["title"], path)]
    photos = "".join(f'<figure class="media"><img src="{ph["src"]}" alt="{e(ph["alt"])}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async">'
                     + f'<figcaption>{e(ph.get("caption", ""))}</figcaption></figure>' for ph in x["photos"])
    facts = [("Service", f'<a href="{x["service_page"]}">{e(x["service_label"])}</a>'), ("Town", f'{e(x["town"])}, MA'), ("Completed", e(x["completed"]))]
    if x.get("equipment"):
        facts.append(("Equipment", "<br>".join(e(q) for q in x["equipment"])))
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    note = ('<div class="sample-note" role="note"><strong>Sample layout, not a real project.</strong> This page shows the project template for review. '
            'It is only in the preview and will not be published.</div>' if sample else "")
    body = (f'<section class="band"><div class="wrap article-grid"><div class="prose">{note}<dl class="facts">{dl}</dl>'
            f'<h2>The original problem</h2><p>{e(x["problem"])}</p><h2>The work</h2><ul>{"".join(f"<li>{e(w)}</li>" for w in x["work"])}</ul>'
            f'<div class="gallery">{photos}</div>'
            f'<p>Related service: <a href="{x["service_page"]}">{e(x["service_label"])}</a></p></div>'
            f'<div class="aside">{side_card(p)}</div></div></section>')
    page(path, f'{x["title"]} in {x["town"]}, MA', x["summary"], page_hero(e(x["title"]), f'{x["service_label"]} in {x["town"]}, MA.', trail),
         body, [], trail, preselect=p["service"], noindex=sample)


def build_projects():
    trail = [("Home", "/"), ("Projects", "/projects/")]
    real = (f'<section class="band"><div class="wrap"><h2>Recent work</h2><ul class="cards cards--3">{"".join(project_card(x) for x in PROJECTS)}</ul></div></section>'
            if PROJECTS else "")
    body = (projects_section(home=False) + real +
            '<section class="band"><div class="wrap narrow prose"><h2>More projects coming</h2><p>We are adding detailed write-ups of local jobs: the town, the scope, the materials, how long it took, the result, and photos taken with the homeowner\'s permission.</p>'
            '<p>Want to see similar work near you? Ask us for references when you request an estimate.</p>'
            '<h2>What every project includes</h2><ul><li>A site visit before any recommendation</li><li>A written estimate with the scope, materials or equipment, and warranty terms</li>'
            '<li>The permits required for the work</li><li>A clean job site and a final walkthrough with you</li></ul>'
            '<h2>Explore by service</h2><ul><li><a href="/roofing/roof-replacement/">Roof replacement</a> and <a href="/roofing/roof-repair/">roof repair</a></li>'
            '<li><a href="/hvac/heat-pumps/">Heat pumps</a> and <a href="/hvac/ductless-mini-split/">ductless mini-splits</a></li>'
            '<li><a href="/solar/solar-panel-installation/">Solar panels</a> and <a href="/solar/solar-battery-storage/">battery storage</a></li></ul></div></section>')
    page("/projects/", "Roofing, Heat Pump & Solar Projects | Woburn, MA",
         "Roofing, heat pump and solar projects by Lumio Builders in Woburn, MA and nearby communities: the problem, the work done and photos.",
         page_hero("Projects", "Before and after examples, and documented local jobs as we add them.", trail), body, [], trail)
    for x in PROJECTS:
        project_page(x)
    if PREVIEW:
        project_page(SAMPLE_PROJECT, sample=True)


# ------------------------------------------------------------------ static pages
def simple(path, title, desc, h1, lede, name, inner, schema=(), preselect=""):
    trail = [("Home", "/"), (name, path)]
    body = f'<section class="band"><div class="wrap narrow prose">{inner}</div></section>'
    page(path, title, desc, page_hero(h1, lede, trail), body, schema, trail, preselect=preselect)


def build_static():
    roles = ('<h2>Who does what on your project</h2>'
             '<p>Before you sign any contract, including ours, your agreement should state in writing:</p>'
             '<ul><li>Who designs the system and provides the proposal</li><li>Who pulls the permits</li>'
             '<li>Who installs the system</li><li>Who provides the equipment warranties and the workmanship warranty</li><li>Who you call for service</li></ul>'
             '<p>We will walk you through each item for your project.</p>')
    ms_hp = "https://www.masssave.com/en/Rebates-and-Incentives/residential/air-source-heat-pumps"
    simple("/mass-save-installer-partner/", "Mass Save Installer Partner | Heat Pumps in Woburn, MA",
           "Lumio Builders is a Mass Save installer partner for heat pumps in Woburn, MA. How a Mass Save heat pump project works, from the assessment to the rebate.",
           "Mass Save® installer partner", "Heat pump installation planned around Mass Save rebates and the 0% HEAT Loan.", "Mass Save partner",
           '<h2>What it means for you</h2>'
           '<p>Lumio Builders is a Mass Save installer partner for heat pump projects. Mass Save® is the energy-efficiency program sponsored by Massachusetts '
           'utilities. Working with an installer who knows the program helps you plan a heat pump project that can qualify for the rebates available to your home.</p>'
           '<p>Mass Save sets the eligibility rules and the rebate amounts, reviews each application and can change its offers. We do not set or guarantee rebates.</p>'
           '<h2>How a Mass Save heat pump project works</h2><ol>'
           '<li><strong>Home Energy Assessment.</strong> For whole-home heat pump rebates, Mass Save requires a no-cost Home Energy Assessment first, or one of its listed alternatives.</li>'
           '<li><strong>Site visit.</strong> We walk your home, check the existing heating system and the electrical panel, and run a load calculation.</li>'
           '<li><strong>Written proposal.</strong> You get the equipment by brand and model, the number of zones, the scope and the warranty terms in writing.</li>'
           '<li><strong>Installation.</strong> We install the system, test it and show you how to use it.</li>'
           '<li><strong>Rebate application.</strong> We tell you which documents the program asks for and help you prepare them. Mass Save reviews the application and decides the rebate.</li></ol>'
           '<h2>Financing with the HEAT Loan</h2>'
           '<p>Mass Save says eligible customers may receive 0% financing for qualifying upgrades, including heat pumps, through participating lenders. '
           'See <a href="/financing/#heat-loan">financing &amp; incentives</a> for the details and official links.</p>'
           + roles +
           '<h2>Learn more</h2><ul><li><a href="/hvac/mass-save-rebates/">Mass Save heat pump rebates</a></li>'
           '<li><a href="/hvac/heat-pumps/">Heat pump installation</a></li><li><a href="/hvac/ductless-mini-split/">Ductless mini-splits</a></li>'
           f'<li>{ext_link(ms_hp, "Mass Save: air-source heat pumps")}</li></ul>',
           [{"@context": "https://schema.org", "@type": "WebPage", "url": url("/mass-save-installer-partner/"), "about": {"@id": url("/#business")}}],
           preselect="Heating & Cooling")
    old = url("/mass-save-installer-partner/")
    write("/massive-installer-partner/", f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>Moved</title>'
          f'<meta name="robots" content="noindex"><link rel="canonical" href="{old}"><meta http-equiv="refresh" content="0; url=/mass-save-installer-partner/">'
          f'</head><body><p>This page moved to <a href="/mass-save-installer-partner/">Mass Save installer partner</a>.</p></body></html>', sitemap=False)
    lic = ""
    if C["licenses"]:
        lic = "<h2>Licenses</h2><ul>" + "".join(f"<li>{e(k)}: <strong>{e(v)}</strong></li>" for k, v in C["licenses"]) + "</ul>"
        if C["insurance"]:
            lic += f"<p>{e(C['insurance'])}.</p>"
    simple("/about/", "About Lumio Builders | Family-Owned, Woburn, MA",
           "Lumio Builders is a family-owned, Christian home improvement company in Woburn, MA, with more than six years in roofing, heating & cooling and solar.",
           "About Lumio Builders", f'A family-owned, Christian company with more than six years in the industry, serving homeowners from {e(C["city"])}, {e(C["region"])}.', "About",
           '<h2>Our story</h2>'
           f'<p>Lumio Builders is a family-owned home improvement company based in {e(C["city"])}, Massachusetts. For more than six years, our family has worked in the '
           'roofing, heating and cooling, and solar industry, helping homeowners protect their homes, stay comfortable through every New England season and take '
           'control of their energy costs.</p>'
           '<p>We started with a simple commitment: do honest, careful work and treat every customer like family. That commitment has not changed. Lumio is still run '
           'by a family, so when you call us you speak with people who know your project, care about the result and stand behind their work.</p>'
           '<h2>Faith and values</h2>'
           '<p>We are a Christian, family-run business, and our faith guides the way we work every day. It shows in how we treat people: with honesty, respect and '
           'integrity. We say what we will do, we do what we said, and we care for every home as if it belonged to our own family.</p>'
           '<ul><li><strong>Integrity.</strong> Straight answers, clear written estimates and no pressure to buy.</li>'
           '<li><strong>Respect.</strong> For your time, your home and your budget, with a clean, organized job site.</li>'
           '<li><strong>Excellence.</strong> Quality materials and careful workmanship on every project, large or small.</li>'
           '<li><strong>Service.</strong> We stay reachable after the job is done, because our relationship does not end with the last invoice.</li></ul>'
           '<h2>Your satisfaction comes first</h2>'
           '<p>Our goal is not just to finish a project. It is to leave you fully satisfied with the work and with the experience of working with us. That starts by '
           'listening to what you need. We inspect before we recommend, explain your options in plain language, and tell you when a repair is enough instead of a '
           'replacement.</p>'
           '<p>Every estimate is in writing and states the scope, the materials or equipment, and the warranty terms. We keep you informed from the first visit to '
           'the final walkthrough, and if you have a concern at any point, we listen and work with you to resolve it.</p>'
           '<h2>What we do</h2>'
           '<p>We focus on three services: <a href="/roofing/">roofing</a>, <a href="/hvac/">heating &amp; cooling with heat pumps</a>, and '
           '<a href="/solar/">solar with battery backup</a>. Because these systems meet on the roof and at the electrical panel, we help you plan them together, '
           'so each upgrade supports the next.</p>'
           + lic +
           '<p>We are a <a href="/mass-save-installer-partner/">Mass Save installer partner</a> for heat pump projects.</p>'
           '<p>Before you hire any contractor, including us, ask for license numbers and a certificate of insurance and check them.</p>'
           f'<h2>Reviews</h2>{reviews_block()}'
           f'<h2>Let’s work together</h2><p>It would be an honor to earn your trust. <a href="#estimate">Request a free estimate</a> or call us at <a href="tel:{C["phone_e164"]}">{e(C["phone"])}</a>, and a member of our family will help you plan the next step for your home.</p>'
           f'<h2>Not affiliated</h2><p>{e(C["name"])} is not affiliated with other businesses that use the name “Lumio”.</p>',
           [business_schema()])
    simple("/reviews/", "Reviews | Lumio Builders, Woburn, MA",
           "Read Lumio Builders reviews on our Google Business Profile, and leave a review if we worked on your home.",
           "Reviews", "Read what homeowners say on Google, and share your own experience.", "Reviews",
           reviews_block() + '<h2>Worked with us?</h2><p>Your review helps neighbors choose a contractor. You can leave one on our Google Business Profile.</p>'
           '<h2>How to leave a Google review</h2><ol><li>Open our Google Business Profile using the link above.</li><li>Select <strong>Write a review</strong> and choose a star rating.</li>'
           '<li>Tell others what we did, the town, and how the project went. Photos help too.</li></ol>'
           '<h2>What we ask of ourselves</h2><p>As a family-owned company, our goal on every project is a customer who is fully satisfied with the work and with the experience. '
           'If something about your project concerns you, call us at <a href="tel:' + C["phone_e164"] + '">' + e(C["phone"]) + '</a> and we will work with you to resolve it.</p>'
           '<p>Learn more <a href="/about/">about Lumio Builders</a>, or see our <a href="/projects/">projects</a>.</p>')
    ms_heat = "https://www.masssave.com/en/Rebates-and-Incentives/residential/air-source-heat-pumps"
    ms_fin = "https://www.masssave.com/en/Rebates-and-Incentives/financing"
    simple("/financing/", "Financing & Incentives | Lumio Builders, Woburn, MA",
           "Mass Save heat pump rebates, the Mass Save HEAT Loan and Massachusetts solar incentives, with links to the official terms.",
           "Financing &amp; incentives", "Ways to lower the cost of a heat pump or solar project, with links to the official terms.", "Financing",
           f'<p><strong>Last reviewed: {REVIEWED}.</strong> Each program sets its own rules, amounts and rates, and can change them. '
           'Lumio Builders does not set or guarantee rebates, incentives or loan terms. Eligibility depends on the program.</p>'
           f'<h2 id="rebates">Mass Save® rebates</h2><p>Mass Save offers rebates on air-source heat pumps for eligible homes. The amount depends on the type of installation '
           f'and the equipment size. Read our summary of <a href="/hvac/mass-save-rebates/">Mass Save heat pump rebates</a>, or check {ext_link(ms_heat, "Mass Save: air-source heat pumps")}.</p>'
           f'<h2 id="heat-loan">Financing: Mass Save HEAT Loan</h2><p>Mass Save says eligible customers may receive 0% financing up to $25,000 for qualifying upgrades, '
           'including heat pump projects, weatherization and residential batteries enrolled in ConnectedSolutions. Approval is up to participating lenders, '
           f'and Mass Save asks customers to apply before any work begins. Source: {ext_link(ms_fin, "Mass Save: 0% financing")}.</p>'
           '<h2 id="solar">Solar incentives</h2><p>Massachusetts solar incentives include the SMART program, net metering and a state income tax credit. '
           'See our <a href="/solar/smart-incentives/">solar incentives page</a> for links to the official terms. The IRS states that the federal residential clean energy credit '
           'is not available for systems placed in service after December 31, 2025.</p>'
           '<h2 id="eligibility">Check your eligibility</h2><ol><li>Read the requirements on the official program pages linked above.</li>'
           '<li>For whole-home heat pump rebates, Mass Save requires a Home Energy Assessment first, or one of its listed alternatives.</li>'
           '<li>Request an estimate. We will point out which programs may apply to your project so you can confirm them with each program.</li></ol>',
           [{"@context": "https://schema.org", "@type": "WebPage", "url": url("/financing/"), "about": {"@id": url("/#business")}}])
    towns = "".join(f"<li>{e(t)}</li>" for t in C["service_areas"])
    simple("/service-areas/", "Service Areas Near Woburn, MA | Lumio Builders",
           "Lumio Builders is based in Woburn, MA and serves nearby communities for roofing, heat pumps, and solar with battery backup.",
           "Service areas", f'Based in {e(C["city"])}, {e(C["region"])}, serving nearby communities.', "Service areas",
           f'<h2>Communities we serve</h2><ul class="chips">{towns}</ul><p>Not on the list? Send the form or call and we will tell you whether we can help.</p>'
           '<h2>Services in every area</h2><ul>' + "".join(f'<li><a href="/{p["slug"]}/">{e(p["name"])}</a>: ' + ", ".join(f'<a href="{child_path(c)}">{e(c["name"])}</a>' for c in KIDS[p["key"]]) + "</li>" for p in PILLARS) + "</ul>"
           '<h2>Common projects in homes north of Boston</h2>'
           '<p>Many homes in Woburn and the surrounding towns are older colonials, capes and split-levels. A few needs come up again and again:</p><ul>'
           '<li><strong>Roofs and winter weather.</strong> Snow, ice dams and Nor\u2019easter winds are hard on shingles, flashing and ventilation. See <a href="/roofing/storm-damage/">storm damage</a> and <a href="/roofing/roof-replacement/">roof replacement</a>.</li>'
           '<li><strong>Homes without ductwork.</strong> Houses heated by a boiler, radiators or baseboard are good candidates for <a href="/hvac/ductless-mini-split/">ductless mini-splits</a>, which add efficient heat and air conditioning.</li>'
           '<li><strong>Rebates.</strong> Massachusetts homeowners may qualify for <a href="/hvac/mass-save-rebates/">Mass Save heat pump rebates</a> and the 0% HEAT Loan.</li>'
           '<li><strong>Roof and solar together.</strong> If the roof is near the end of its life, replacing it before <a href="/solar/solar-and-roofing/">adding solar</a> avoids removing panels later.</li></ul>'
           '<h2>How a project works in your town</h2><p>We visit your home, explain your options and send a written estimate with the scope, materials or equipment, and warranty terms. '
           'Each town has its own building department, and the permits required for your project are part of the scope we describe in writing.</p>')
    email = f'<li><a href="mailto:{e(C["email"])}">{e(C["email"])}</a></li>' if C["email"] else ""
    hours = ("<li>" + " · ".join(f"{d} {o}–{c}" for d, o, c in C["hours"]) + "</li>") if C["hours"] else ""
    simple("/contact/", "Contact Lumio Builders | Free Estimate in Woburn, MA",
           "Contact Lumio Builders in Woburn, MA for a free roofing, heat pump or solar estimate. Call (774) 381-1273 or send the form.",
           "Contact us", "Call, or send the estimate form below.", "Contact",
           f'<ul class="contact-list"><li><a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}{e(C["phone"])}</a></li>{email}'
           f'<li>{ico("pin")}{e(C["city"])}, {e(C["region"])}</li>{hours}</ul>'
           '<h2>What happens after you contact us</h2><ol><li><strong>We call you</strong> to understand what you need and set a time to visit.</li>'
           '<li><strong>Site visit.</strong> We look at the roof, heating and cooling system or electrical panel, depending on the project.</li>'
           '<li><strong>Written estimate.</strong> Scope, materials or equipment, and warranty terms, in writing.</li>'
           '<li><strong>You decide,</strong> with no pressure to sign.</li></ol>'
           '<h2>Helpful to have ready</h2><ul><li>Photos of the problem area, if there is one</li><li>The age of your roof or heating and cooling system, if you know it</li>'
           '<li>A recent electric bill, for heat pump or solar projects</li><li>Any rebate or financing program you are interested in</li></ul>'
           f'<h2>Where we work</h2><p>We are based in {e(C["city"])} and serve {", ".join(e(t) for t in C["service_areas"][1:-1])} and {e(C["service_areas"][-1])}. '
           'See all <a href="/service-areas/">service areas</a>.</p>'
           '<h2>Our services</h2><ul><li><a href="/roofing/">Roofing</a>: replacement, repair and storm damage</li>'
           '<li><a href="/hvac/">Heating &amp; cooling</a>: heat pumps, ductless mini-splits and AC</li>'
           '<li><a href="/solar/">Solar &amp; battery</a>: panels, battery storage and roof + solar</li></ul>',
           [{"@context": "https://schema.org", "@type": "ContactPage", "url": url("/contact/"), "about": {"@id": url("/#business")}}])

    def bare(path, title, inner, noindex=True, sitemap=False, extra=""):
        h = (head(path, title, title, [], noindex=noindex) + header(path, has_form=False)
             + f'<main id="main"><section class="page-hero"><div class="wrap narrow">{inner}</div></section></main>' + extra + footer(has_form=False))
        write(path, h, sitemap=sitemap)
    credits = "".join(f'<li>{e(a)}: {ext_link(b, "Unsplash")}</li>' for a, b in PHOTO_CREDITS)
    bare("/photo-credits/", "Photo credits", f'<h1>Photo credits</h1><div class="prose"><p>The service photos on our roofing, heating &amp; cooling and solar cards, and the home exterior photo, are from Unsplash and used under the '
         f'{ext_link("https://unsplash.com/license", "Unsplash License")}. They illustrate our services and do not show Lumio Builders projects. '
         'Their authors do not endorse Lumio Builders.</p><ul>' + credits + '</ul><p>The home page hero, the interactive house and the heat pump and solar before-and-after examples were created with AI as illustrations. '
         'They do not show real homes or Lumio Builders projects.</p></div>', noindex=True, sitemap=False)
    reply = e(C["response_time"]) + "." if C["response_time"] else "We will contact you using the details you provided."
    bare("/thank-you/", "Thank you", f'<h1>Thank you. We received your request.</h1><p>{reply} If it is urgent, call '
         f'<a href="tel:{C["phone_e164"]}" data-track="phone">{e(C["phone"])}</a>.</p><p><a class="btn btn--gold" href="/">Back to home</a></p>')
    bare("/404.html", "Page not found", '<h1>Page not found</h1><p>The page you are looking for has moved. Try <a href="/roofing/">roofing</a>, '
         '<a href="/hvac/">heating &amp; cooling</a> or <a href="/solar/">solar &amp; battery</a>.</p><p><a class="btn btn--gold" href="/">Back to home</a></p>')
    contact = f'call <a href="tel:{C["phone_e164"]}">{e(C["phone"])}</a>' + (f' or email <a href="mailto:{e(C["email"])}">{e(C["email"])}</a>' if C["email"] else "")
    analytics = ("We use Google Analytics to understand how the site is used. Analytics events record which service and page were involved, never your name, phone or email."
                 if C["ga4_id"] else "This site does not currently use analytics or advertising cookies.")
    bare("/privacy/", "Privacy Policy", f'<h1>Privacy policy</h1><div class="prose"><p>{e(C["name"])} collects the information you submit in our estimate form '
         '(service, name, phone, ZIP code, and email if you provide it) only to respond to your request. Form submissions are processed by ' + ("our website host, Netlify," if C["host"] == "netlify" else "our form service, Web3Forms,") + f' '
         f'and delivered to our team by email. We do not sell your information.</p><p>{analytics}</p><p>Our home page shows an embedded Google Map, which is loaded from Google when you scroll to it. Google’s privacy policy applies to that map.</p><p>To access or delete your information, {contact}.</p>'
         f'<p>Last updated {datetime.date.today().strftime("%B %-d, %Y")}.</p></div>', noindex=True, sitemap=False)


def build_meta():
    sm = "".join(f'<url><loc>{url(p)}</loc><lastmod>{m}</lastmod></url>' for p, m in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    if PREVIEW:
        robots = "User-agent: *\nDisallow: /\n"
    else:
        robots = f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {url('/sitemap.xml')}\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(robots)
    open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({"name": C["name"], "short_name": "Lumio", "start_url": "/", "display": "standalone",
        "background_color": "#FAF8F3", "theme_color": "#FAF8F3", "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))
    lines = [f"# {C['name']}", "", f"> Roofing, heating & cooling (heat pumps), and solar & battery installation in {C['city']}, {C['region']} and nearby communities.", ""]
    for p in PILLARS:
        lines += [f"## {p['name']}", f"- [{p['name']}]({url('/' + p['slug'] + '/')})"] + [f"- [{c['name']}]({url(child_path(c))})" for c in KIDS[p["key"]]] + [""]
    lines += ["## Guides"] + [f"- [{x['title']}]({url('/blog/' + x['slug'] + '/')})" for x in POSTS]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(lines) + "\n")
    hdr = ("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
           "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n")
    if PREVIEW:
        hdr += "  X-Robots-Tag: noindex, nofollow\n"
    hdr += "/assets/*\n  Cache-Control: public, max-age=3600, must-revalidate\n/img/*\n  Cache-Control: public, max-age=2592000\n"
    host_name = C["domain"].split("//")[1]
    if C["host"] != "netlify":
        open(os.path.join(OUT, "CNAME"), "w").write(host_name + "\n")   # GitHub Pages custom domain
        open(os.path.join(OUT, ".nojekyll"), "w").write("")
        for f in ("netlify.toml",):
            if os.path.exists(os.path.join(OUT, f)):
                os.remove(os.path.join(OUT, f))
        return
    open(os.path.join(OUT, "_headers"), "w").write(hdr)
    host = C["domain"].split("//")[1]
    apex = host[4:] if host.startswith("www.") else host
    open(os.path.join(OUT, "_redirects"), "w").write(f"https://{apex}/* https://{host}/:splat 301!\nhttp://{apex}/* https://{host}/:splat 301!\n")


def check_build():
    """Fail the build if a production page carries noindex, or a preview page lacks it."""
    bad = []
    for dp, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(".html"):
                continue
            s = open(os.path.join(dp, f), encoding="utf-8").read()
            rel = os.path.relpath(os.path.join(dp, f), OUT)
            noindex = 'content="noindex' in s
            expected = PREVIEW or rel in ("thank-you/index.html", "404.html", "photo-credits/index.html", "privacy/index.html", "massive-installer-partner/index.html")
            if noindex != expected:
                bad.append(rel)
    if C["host"] == "netlify":
        hdr = open(os.path.join(OUT, "_headers")).read()
        if ("X-Robots-Tag" in hdr) != PREVIEW:
            bad.append("_headers")
    elif not C["web3forms_key"] and not PREVIEW:
        bad.append("web3forms_key is empty: the estimate form would not deliver")
    if bad:
        raise SystemExit(f"Indexing check FAILED ({'preview' if PREVIEW else 'production'}): {bad}")


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "src"), OUT)
    build_home()
    for p in PILLARS:
        build_pillar(p)
    for c in CHILDREN:
        build_child(c)
    build_projects()
    build_blog()
    build_static()
    build_meta()
    check_build()
    print(f"Built {len(PAGES)} indexable pages into {OUT} ({'PREVIEW, noindex' if PREVIEW else 'production'})")
    missing = [k for k in ("google_rating", "reviews", "licenses", "warranty", "hours", "email", "response_time", "ga4_id") if not C[k]]
    if missing:
        print("Omitted until verified:", ", ".join(missing))


if __name__ == "__main__":
    main()
