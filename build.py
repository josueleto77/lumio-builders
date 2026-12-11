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
    "partner": "Massive",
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
    "web3forms_key": "81644512-d9b1-4901-b178-ef073bfb18e8",         # GitHub Pages only: public access key from web3forms.com (delivers to the owner's email)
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
             .replace("{partner}", C["partner"]).replace("{reviewed}", REVIEWED))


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


# Photos. Only the roof before/after set are photographs (supplied by the owner;
# provenance to be confirmed). Everything else is an AI-generated illustrative image and is labeled so.
PHOTOS = {
    "roof": {"src": "/img/roof-after-wide.webp", "srcset": "/img/roof-after-wide-360.webp 360w, /img/roof-after-wide.webp 618w",
             "w": 618, "h": 464, "alt": "Newly replaced asphalt shingle roof", "illustration": False},
    "hvac": {"src": "/img/hvac-ai.webp", "srcset": "/img/hvac-ai-480.webp 480w, /img/hvac-ai.webp 960w", "w": 960, "h": 720,
             "alt": "AI-generated illustrative image of a ductless heat pump outdoor unit beside a house", "illustration": True},
    "solar": {"src": "/img/solar-ai.webp", "srcset": "/img/solar-ai-480.webp 480w, /img/solar-ai.webp 960w", "w": 960, "h": 720,
              "alt": "AI-generated illustrative image of a New England home with rooftop solar panels", "illustration": True},
}


def figure(key, cls="", sizes="(min-width: 960px) 360px, 100vw", lazy=True, caption=""):
    p = PHOTOS[key]
    ss = f' srcset="{p["srcset"]}" sizes="{sizes}"' if p["srcset"] else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    tag = '<span class="tag">AI-generated image</span>' if p["illustration"] else ""
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="media {cls}"><img src="{p["src"]}"{ss} alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}"{ld}>'
            f'{tag}{cap}</figure>')


# ------------------------------------------------------------------ head / header / footer
import hashlib
def asset(path):
    """Cache-busting URL: /assets/x.css?v=<content hash> so browsers never mix old and new files."""
    h = hashlib.sha1(open(os.path.join(ROOT, "src", path.lstrip("/")), "rb").read()).hexdigest()[:10]
    return f"{path}?v={h}"


def head(path, title, desc, schema, og_type="website", noindex=False, preload=""):
    title, desc = loc_tokens(title), loc_tokens(desc)
    full = title if (C["name"] in title or len(title) > 44) else f"{title} | {C['name']}"
    robots = "noindex, nofollow" if (PREVIEW or noindex) else "index, follow, max-image-preview:large"
    ga = ""
    if C["ga4_id"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["ga4_id"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{C["ga4_id"]}");</script>')
    gsc = f'<meta name="google-site-verification" content="{e(C["gsc_verification"])}">' if C["gsc_verification"] else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>' for s in schema)
    fonts = "https://fonts.googleapis.com/css2?family=Outfit:wght@600;700&family=DM+Sans:opsz,wght@9..40,400;9..40,600&display=swap"
    return f'''<!doctype html><html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{url(path)}">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{e(C["name"])}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(path)}"><meta property="og:image" content="{url("/img/og-image.png")}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{url("/img/og-image.png")}">
{gsc}<meta name="theme-color" content="#FAF8F3">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/img/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
{preload}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="stylesheet" href="{asset("/assets/styles.css")}">{ga}{ld}</head><body>'''


NAV = [("Roofing", "/roofing/"), ("Heating &amp; Cooling", "/hvac/"), ("Solar &amp; Battery", "/solar/"),
       ("Projects", "/projects/"), ("Service Areas", "/service-areas/")]
SECONDARY = [("About", "/about/"), ("Reviews", "/reviews/"), ("Guides", "/blog/"), ("Contact", "/contact/")]


def section_of(path):
    for _, href in NAV + SECONDARY:
        if path.startswith(href):
            return href
    return ""


def header(path, has_form=True):
    cur = section_of(path)
    est = "#estimate" if has_form else "/contact/#estimate"

    def li(label, href, cls=""):
        a = ' aria-current="page"' if href == path else (' aria-current="true"' if href == cur else "")
        return f'<li{(" class=" + chr(34) + cls + chr(34)) if cls else ""}><a href="{href}"{a}>{label}</a></li>'
    primary = "".join(li(l, h) for l, h in NAV)
    secondary = "".join(li(l, h, "nav-secondary") for l, h in SECONDARY)
    util = "".join(f'<li><a href="{h}"' + (' aria-current="page"' if h == path else "") + f'>{l}</a></li>' for l, h in SECONDARY)
    banner = ('<aside class="preview-banner" aria-label="Preview notice">Preview build: not the live site. Hidden from search engines.</aside>' if PREVIEW else "")
    return (f'{banner}<a class="skip-link" href="#main">Skip to content</a>'
            f'<section class="utility" aria-label="Contact and company links"><div class="wrap"><span>{ico("pin")}Based in {e(C["city"])}, {e(C["region"])}</span>'
            f'<nav aria-label="Company"><ul>{util}</ul></nav>'
            f'<a class="utility-phone" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}{e(C["phone"])}</a></div></section>'
            f'<header class="site-header"><div class="wrap bar">{brand()}'
            f'<button class="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false">'
            f'<span class="i-open">{ico("menu")}</span><span class="i-close">{ico("close")}</span><span class="nav-toggle-label">Menu</span></button>'
            f'<nav class="nav" id="site-nav" aria-label="Main"><ul class="nav-list">{primary}{secondary}'
            f'<li class="nav-secondary"><a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call {e(C["phone"])}</a></li></ul>'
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
    return (f'<footer class="site-footer"><div class="wrap"><div class="footer-grid"><div class="footer-about">{brand()}'
            f'<p>Roofing, heating &amp; cooling, and solar &amp; battery for {e(C["city"])}, {e(C["region"])} and nearby communities.</p>'
            f'<ul class="footer-contact"><li><a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}{e(C["phone"])}</a></li>{email}'
            f'<li>{ico("pin")}{e(C["city"])}, {e(C["region"])}</li>{hours}</ul></div>{cols}'
            f'<div><h2>Company</h2><ul><li><a href="/about/">About</a></li><li><a href="/projects/">Projects</a></li><li><a href="/reviews/">Reviews</a></li>'
            f'<li><a href="/blog/">Guides</a></li><li><a href="/service-areas/">Service areas</a></li><li><a href="/contact/">Contact</a></li></ul></div></div>'
            f'<div class="footer-bottom"><span>© {datetime.date.today().year} {e(C["name"])}, {e(C["city"])}, {e(C["region"])}. '
            f'Not affiliated with other companies that use the name “Lumio”.</span>'
            f'<span><a href="/privacy/">Privacy policy</a> · <a href="/sitemap.xml">Sitemap</a></span></div></div></footer>'
            f'<nav class="action-bar" aria-label="Quick actions" data-action-bar><a class="btn btn--outline" href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call</a>'
            f'<a class="btn btn--gold" href="{est}">Free Estimate</a></nav>'
            f'<script src="{asset("/assets/main.js")}" defer></script></body></html>')


# ------------------------------------------------------------------ estimate form (same Netlify form "estimate" on every page)
def quote_form(page_path, preselect=""):
    opts = "".join(f'<option{" selected" if s == preselect else ""}>{e(s)}</option>' for s in SERVICES)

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
    return f'''{open_tag}<input type="hidden" name="page" value="{e(page_path)}"><input type="hidden" name="_started" value="">
{trap}
<p class="form-note"><span aria-hidden="true">*</span> Required</p>
<div class="error-summary" role="alert" tabindex="-1" hidden></div>
{f("f-service", "What do you need?", f'<select id="f-service" name="service" required aria-describedby="f-service-error">{"" if preselect else "<option value=\"\" selected>Choose a service</option>"}{opts}</select>')}
<div class="form-grid">
{f("f-name", "Name", '<input id="f-name" name="name" type="text" autocomplete="name" required minlength="2" aria-describedby="f-name-error">')}
{f("f-phone", "Phone", '<input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="f-phone-error">')}
{f("f-zip", "ZIP code", '<input id="f-zip" name="zip" type="text" autocomplete="postal-code" inputmode="numeric" required pattern="[0-9]{5}" maxlength="5" aria-describedby="f-zip-error">')}
{f("f-email", "Email", '<input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-email-error">', req=False)}
</div>
<div class="field field--check"><label class="check" for="f-consent"><input id="f-consent" name="consent" type="checkbox" value="yes" required aria-describedby="f-consent-error"><span>I agree that {e(C["name"])} may contact me about this request by phone, text or email. <span class="req" aria-hidden="true">*</span></span></label>
<span class="field-error" id="f-consent-error"></span></div>
<p class="fine">We use your details only to respond to this request. See our <a href="/privacy/">privacy policy</a>.</p>
<button class="btn btn--gold btn--block" type="submit">Request my free estimate</button>
<p class="form-status" role="status" aria-live="polite"></p></form>'''


def next_steps_list():
    s = [("We get in touch", "We contact you using the details you send to ask a few questions about your home and the project."),
         ("Site visit", "We look at the roof, the heating and cooling system, or the electrical panel and roof for solar, depending on the job."),
         ("Written estimate", "You receive a written estimate with the scope, equipment or materials, and warranty terms."),
         ("You decide", "No pressure. Ask questions, compare quotes, and schedule the work when you are ready.")]
    if C["response_time"]:
        s[0] = ("We get in touch", e(C["response_time"]))
    return s


def estimate_section(page_path, preselect="", areas=False):
    if areas:
        towns = "".join(f"<li>{e(t)}</li>" for t in C["service_areas"])
        side = (f'<h2 id="estimate-title">Service areas &amp; free estimate</h2><p>Based in {e(C["city"])}, we work in {e(C["city"])} and nearby communities:</p>'
                f'<ul class="chips">{towns}</ul><p>Not on the list? Send the form or call and we will tell you if we can help. '
                f'<a href="/service-areas/">More about service areas</a></p>')
    else:
        steps = "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in next_steps_list())
        side = (f'<h2 id="estimate-title">Get a free estimate</h2><p>Tell us what you need. It takes about a minute.</p>'
                f'<h3>What happens next</h3><ol class="next-list">{steps}</ol>')
    side += f'<p class="call-line">Prefer to talk? <a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}Call {e(C["phone"])}</a></p>'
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
    ai = '<span class="ba-ai" aria-hidden="true">AI-generated image</span>' if b["ai"] else ""
    return (f'<figure class="ba-figure"><div class="ba" style="--pos:50%;aspect-ratio:{b["w"]} / {b["h"]}">'
            f'<img class="ba-after" src="{b["after"]}" srcset="{b["after_set"]}" sizes="{sizes}" alt="{e(b["after_alt"])}" width="{b["w"]}" height="{b["h"]}" loading="lazy" decoding="async">'
            f'<img class="ba-before" src="{b["before"]}" srcset="{b["before_set"]}" sizes="{sizes}" alt="{e(b["before_alt"])}" width="{b["w"]}" height="{b["h"]}" loading="lazy" decoding="async">'
            f'<span class="ba-line" aria-hidden="true"></span><span class="ba-handle" aria-hidden="true">{ico("drag")}</span>'
            '<span class="ba-tag ba-tag--before" aria-hidden="true">Before</span><span class="ba-tag ba-tag--after" aria-hidden="true">After</span>'
            f'{ai}<input type="range" min="0" max="100" value="50" step="1" aria-label="{e(b["label"])}: amount of the before image shown" aria-valuetext="50% before"></div>'
            f'{cap}</figure>')


WORK_ITEMS = [
    ("roof-wide", "Roof replacement", "Full roof replacement: worn roofing removed and a new asphalt shingle roof installed.", "/roofing/roof-replacement/", "Roof replacement"),
    ("hvac", "Heat pump upgrade", "Illustrative example of replacing an old window AC with a ductless heat pump that heats and cools. AI-generated image, not a Lumio job.", "/hvac/heat-pumps/", "Heat pumps"),
    ("solar", "Solar + battery", "Illustrative example of adding rooftop solar panels and a home battery. AI-generated image, not a Lumio job.", "/solar/solar-battery-storage/", "Solar + battery"),
]


def work_cards(h="h3"):
    sizes = "(min-width: 960px) 360px, (min-width: 640px) 50vw, 100vw"
    out = "".join(f'<li class="card work-card">{ba_slider(k, caption=False, sizes=sizes)}<div class="card-body"><{h}>{e(t)}</{h}><p>{e(d)}</p>'
                  f'<a class="text-link more" href="{u}">{e(lnk)} {ico("arrow")}</a></div></li>' for k, t, d, u, lnk in WORK_ITEMS)
    return f'<ul class="cards cards--3 work-cards">{out}</ul>'


def service_cards():
    out = ""
    for p in PILLARS:
        out += (f'<li class="card"><a class="card-link" href="/{p["slug"]}/">{figure(p["photo"], sizes="(min-width: 960px) 360px, (min-width: 640px) 50vw, 100vw")}'
                f'<div class="card-body"><h3>{e(p["name"])}</h3><p>{e(loc_tokens(p["card"]))}</p>'
                f'<span class="more">{e(p["name"])} services {ico("arrow")}</span></div></a></li>')
    return f'<ul class="cards cards--3">{out}</ul>'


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


def trust_section():
    if C["licenses"]:
        lic = "<ul class=\"plain\">" + "".join(f"<li>{e(k)}: <strong>{e(v)}</strong></li>" for k, v in C["licenses"]) + "</ul>"
        if C["insurance"]:
            lic += f"<p>{e(C['insurance'])}.</p>"
        lic += '<p><a href="/about/">More about us</a></p>'
    else:
        lic = ('<p>Before you hire any contractor, ask for license numbers and a certificate of insurance, '
               'and check them yourself. We will provide ours on request.</p><p><a href="/about/">More about us</a></p>')
    war = (f"<p>{e(C['warranty'])}.</p>" if C["warranty"] else
           "<p>Every proposal should spell out the manufacturer warranty and the workmanship warranty, and who stands behind each one. Ask us to show you both before you sign.</p>")
    cols = [("Reviews", reviews_block(compact=True)), ("Licenses &amp; insurance", lic), ("Warranty", war)]
    lis = "".join(f'<div class="trust-col"><h3>{a}</h3>{b}</div>' for a, b in cols)
    return (f'<section class="band band--alt" aria-labelledby="trust-title"><div class="wrap"><h2 id="trust-title">Check us out before you call</h2>'
            f'<div class="trust-grid">{lis}</div></div></section>')


def steps_section():
    lis = "".join(f'<li><span class="step-num" aria-hidden="true">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(next_steps_list()))
    return (f'<section class="band" aria-labelledby="steps-title"><div class="wrap"><h2 id="steps-title">What happens after you request an estimate</h2>'
            f'<ol class="steps">{lis}</ol></div></section>')


# ------------------------------------------------------------------ business schema (verified facts only)
def business_schema():
    s = {"@context": "https://schema.org", "@type": ["HomeAndConstructionBusiness", "RoofingContractor", "HVACBusiness"],
         "@id": url("/#business"), "name": C["name"], "url": url("/"), "logo": url("/img/logo.png"), "image": url("/img/og-image.png"),
         "telephone": C["phone_e164"],
         "address": {"@type": "PostalAddress", "addressLocality": C["city"], "addressRegion": C["region"], "addressCountry": "US"},
         "areaServed": area_served(),
         "description": f"Roofing, heating & cooling, and solar & battery installation in {C['city']}, {C['region']} and nearby communities.",
         "knowsAbout": ["Roof replacement", "Roof repair", "Heat pumps", "Ductless mini-splits", "Solar panel installation", "Battery storage"]}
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
         areas=False, noindex=False, sitemap=True, preload=""):
    sch = list(schema) + ([crumbs_schema(trail)] if trail else [])
    html_ = (head(path, title, desc, sch, og_type=og_type, noindex=noindex, preload=preload) + header(path) + '<main id="main">'
             + hero_html + body + estimate_section(path, preselect, areas) + "</main>" + footer())
    write(path, html_, lastmod, sitemap=sitemap and not noindex)


def featured_projects():
    real = [p for p in PROJECTS if p.get("featured")][:3] or PROJECTS[:3]
    if real:
        cards = "".join(project_card(p) for p in real)
        inner = f'<ul class="cards cards--3">{cards}</ul>'
    else:
        inner = (work_cards() + '<p class="muted work-note">Detailed local project write-ups, with the town, the original problem, the work done and the equipment used, are being added. '
                 'Ask us for references from jobs near you.</p>')
    return (f'<section class="band" aria-labelledby="projects-title"><div class="wrap"><div class="section-head section-head--row">'
            f'<h2 id="projects-title">Recent work</h2><a href="/projects/">All projects {ico("arrow")}</a></div>{inner}</div></section>')


def build_home():
    hero = (f'<section class="hero"><div class="wrap hero-grid"><div class="hero-copy">'
            f'<h1>Roofing, HVAC &amp; Solar in Woburn, MA</h1>'
            f'<p class="lede">Roof replacement, heat pump installation, and solar with battery backup for Woburn and nearby communities.</p>'
            f'{actions()}</div>'
            f'<picture class="hero-media"><source media="(min-width: 960px)" srcset="/img/roof-after-wide.webp 618w" sizes="520px">'
            f'<img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="Newly replaced asphalt shingle roof" width="618" height="464" fetchpriority="high"></picture></div></section>')
    services = (f'<section class="band" aria-labelledby="svc-title"><div class="wrap"><h2 id="svc-title">What we do</h2>{service_cards()}</div></section>')
    body = services + featured_projects() + trust_section() + steps_section()
    schema = [business_schema(), {"@context": "https://schema.org", "@type": "WebSite", "@id": url("/#website"), "url": url("/"), "name": C["name"],
                                  "publisher": {"@id": url("/#business")}, "inLanguage": "en-US"}]
    page("/", "Roofing, HVAC & Solar in Woburn, MA | Lumio Builders",
         "Roof replacement, heat pump installation, and solar with battery backup for Woburn, MA and nearby communities. Request a free estimate or call (774) 381-1273.",
         hero, body, schema, areas=True,
         preload='<link rel="preload" as="image" href="/img/roof-after-wide.webp" media="(min-width: 960px)" fetchpriority="high">')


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
    tag = '<span class="tag">AI-generated image</span>' if ph.get("illustration") else ""
    return (f'<li class="card"><a class="card-link" href="/projects/{x["slug"]}/"><figure class="media"><img src="{ph["src"]}" alt="{e(ph["alt"])}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async">{tag}</figure>'
            f'<div class="card-body"><span class="post-cat">{e(PILLAR[x["service"]]["name"])} · {e(x["town"])}, MA</span><h3>{e(x["title"])}</h3>'
            f'<p>{e(x["summary"])}</p><span class="more">View project {ico("arrow")}</span></div></a></li>')


def project_page(x, sample=False):
    path = f'/projects/{x["slug"]}/'
    p = PILLAR[x["service"]]
    trail = [("Home", "/"), ("Projects", "/projects/"), (x["title"], path)]
    photos = "".join(f'<figure class="media"><img src="{ph["src"]}" alt="{e(ph["alt"])}" width="{ph["w"]}" height="{ph["h"]}" loading="lazy" decoding="async">'
                     + ('<span class="tag">AI-generated image</span>' if ph.get("illustration") else "") + f'<figcaption>{e(ph.get("caption", ""))}</figcaption></figure>' for ph in x["photos"])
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
    if PROJECTS:
        inner = f'<ul class="cards cards--3">{"".join(project_card(x) for x in PROJECTS)}</ul>'
    else:
        inner = (work_cards("h2") + '<div class="prose work-note"><h2>More projects coming</h2><p>We are adding detailed write-ups of local jobs: the town, the original problem, the work done, the equipment used, and photos taken with the homeowner\'s permission.</p>'
                 '<p>Want to see similar work near you? Ask us for references when you request an estimate.</p></div>')
    body = f'<section class="band"><div class="wrap">{inner}</div></section>'
    page("/projects/", "Roofing, Heat Pump & Solar Projects | Woburn, MA",
         "Roofing, heat pump and solar projects by Lumio Builders in Woburn, MA and nearby communities: the problem, the work done and photos.",
         page_hero("Projects", "Real jobs, documented: the town, the original problem, the work done and the equipment used.", trail), body, [], trail)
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
    P = e(C["partner"])
    roles = ('<h2>Who does what on a solar project</h2>'
             f'<p>Lumio Builders is an installer partner with {P}. When a solar project goes through {P}, more than one company may be involved. '
             'Before you sign, your agreement should state, in writing:</p>'
             '<ul><li>Who designs the system and provides the proposal</li><li>Who pulls the permits and submits the utility interconnection application</li>'
             '<li>Who installs the system</li><li>Who provides the equipment warranties and the workmanship warranty</li><li>Who you call for service</li></ul>'
             '<p>We will walk you through each item for your project.</p>')
    simple("/massive-installer-partner/", f'{C["partner"]} Installer Partner | Solar in Woburn, MA',
           f'Lumio Builders is an installer partner with {C["partner"]}. What it means for a solar project in Woburn, MA, and who handles permits, installation and warranty.',
           f'Installer partner with {P}', 'What the partnership means for your solar project, and who is responsible for what.', f'{C["partner"]} partnership',
           roles + '<p>Learn more about <a href="/solar/">solar &amp; battery</a> or <a href="/solar/solar-and-roofing/">roof + solar</a>.</p>', preselect="Solar & Battery")
    lic = ""
    if C["licenses"]:
        lic = "<h2>Licenses</h2><ul>" + "".join(f"<li>{e(k)}: <strong>{e(v)}</strong></li>" for k, v in C["licenses"]) + "</ul>"
        if C["insurance"]:
            lic += f"<p>{e(C['insurance'])}.</p>"
    simple("/about/", "About Lumio Builders | Roofing, HVAC & Solar in Woburn, MA",
           "About Lumio Builders, a Woburn, MA contractor for roofing, heat pumps and solar with battery backup, and how our Massive solar partnership works.",
           "About Lumio Builders", f'A {e(C["city"])}-based contractor for roofs, heating &amp; cooling, and solar &amp; battery.', "About",
           f'<h2>Who we are</h2><p>Lumio Builders is based in {e(C["city"])}, {e(C["region"])}. We focus on three things: roofing, heating &amp; cooling with heat pumps, '
           'and solar with battery backup. Because these systems meet on the roof and at the electrical panel, it helps to plan them together.</p>'
           + lic +
           '<h2>How we work</h2><ul><li>We inspect before we recommend, and we tell you when a repair is enough.</li>'
           '<li>Written estimates that state the scope, materials or equipment, and warranty terms.</li>'
           '<li>Before you hire any contractor, including us, ask for license numbers and a certificate of insurance and check them.</li></ul>'
           + roles +
           f'<h2>Reviews</h2>{reviews_block()}'
           f'<h2>Not affiliated</h2><p>{e(C["name"])} is not affiliated with other businesses that use the name “Lumio”.</p>',
           [business_schema()])
    simple("/reviews/", "Reviews | Lumio Builders, Woburn, MA",
           "Read Lumio Builders reviews on our Google Business Profile, and leave a review if we worked on your home.",
           "Reviews", "Read what homeowners say on Google, and share your own experience.", "Reviews",
           reviews_block() + '<h2>Worked with us?</h2><p>Your review helps neighbors choose a contractor. You can leave one on our Google Business Profile.</p>')
    towns = "".join(f"<li>{e(t)}</li>" for t in C["service_areas"])
    simple("/service-areas/", "Service Areas Near Woburn, MA | Lumio Builders",
           "Lumio Builders is based in Woburn, MA and serves nearby communities for roofing, heat pumps, and solar with battery backup.",
           "Service areas", f'Based in {e(C["city"])}, {e(C["region"])}, serving nearby communities.', "Service areas",
           f'<h2>Communities we serve</h2><ul class="chips">{towns}</ul><p>Not on the list? Send the form or call and we will tell you whether we can help.</p>'
           '<h2>Services in every area</h2><ul>' + "".join(f'<li><a href="/{p["slug"]}/">{e(p["name"])}</a>: ' + ", ".join(e(c["name"]) for c in KIDS[p["key"]]) + "</li>" for p in PILLARS) + "</ul>")
    email = f'<li><a href="mailto:{e(C["email"])}">{e(C["email"])}</a></li>' if C["email"] else ""
    hours = ("<li>" + " · ".join(f"{d} {o}–{c}" for d, o, c in C["hours"]) + "</li>") if C["hours"] else ""
    simple("/contact/", "Contact Lumio Builders | Free Estimate in Woburn, MA",
           "Contact Lumio Builders in Woburn, MA for a free roofing, heat pump or solar estimate. Call (774) 381-1273 or send the form.",
           "Contact us", "Call, or send the estimate form below.", "Contact",
           f'<ul class="contact-list"><li><a href="tel:{C["phone_e164"]}" data-track="phone">{ico("phone")}{e(C["phone"])}</a></li>{email}'
           f'<li>{ico("pin")}{e(C["city"])}, {e(C["region"])}</li>{hours}</ul>',
           [{"@context": "https://schema.org", "@type": "ContactPage", "url": url("/contact/"), "about": {"@id": url("/#business")}}])

    def bare(path, title, inner, noindex=True, sitemap=False, extra=""):
        h = (head(path, title, title, [], noindex=noindex) + header(path, has_form=False)
             + f'<main id="main"><section class="page-hero"><div class="wrap narrow">{inner}</div></section></main>' + extra + footer(has_form=False))
        write(path, h, sitemap=sitemap)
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
         f'and delivered to our team by email. We do not sell your information.</p><p>{analytics}</p><p>To access or delete your information, {contact}.</p>'
         f'<p>Last updated {datetime.date.today().strftime("%B %-d, %Y")}.</p></div>', noindex=False, sitemap=True)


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
            expected = PREVIEW or rel in ("thank-you/index.html", "404.html")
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
