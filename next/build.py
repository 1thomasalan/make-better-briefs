# Make Better Briefs · multi-page site generator. Run from anywhere:  python3 next/build.py [github|cloudflare]
# Every page shares one header and footer from this file, so nav, CTAs and SEO tags stay consistent.
# The output folder (next/) is fully self-contained and uses RELATIVE paths everywhere, so the same files work under
# https://1thomasalan.github.io/make-better-briefs/next/ and at the root of makebetterbriefs.com (Cloudflare Pages).
# Only 404.html needs an absolute path (it is served at any URL), taken from BASE_PATH below. See DEPLOY.md.
import json, os, sys, html as H

# ---- Deploy target ------------------------------------------------------------------------------------------
# "github"     = test preview on GitHub Pages (/make-better-briefs/next/): every page noindex, OG image from github.io
# "cloudflare" = production on Cloudflare Pages at https://makebetterbriefs.com/: indexable
DEPLOY_TARGET = (sys.argv[1] if len(sys.argv) > 1 else "github")
assert DEPLOY_TARGET in ("github", "cloudflare"), "target must be github or cloudflare"
PREVIEW = DEPLOY_TARGET == "github"
BUILD_DATE = "2026-11-29"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = HERE                       # where pages are written (deploy this folder as-is)
SITE = "https://makebetterbriefs.com/"  # canonical, og:url, sitemap, JSON-LD and llms.txt always use the main domain
PREVIEW_URL = "https://1thomasalan.github.io/make-better-briefs/next/"
BASE = SITE
OG_IMAGE = (PREVIEW_URL if PREVIEW else SITE) + "og-image.jpg"
BASE_PATH = "/make-better-briefs/next/" if PREVIEW else "/"   # absolute URL path of the site root, used by 404.html only
ROOT_PATH = BASE_PATH
ASSET_REL = "assets/"                # sample images + PDFs live in next/assets/ (copied from the repo's /assets/)

# ---- Search Console + analytics (paste values here, then rebuild) --------------------------------------------
GSC_VERIFICATION = ""                # Google Search Console "HTML tag" content value, e.g. "abc123..." → <meta name="google-site-verification">
FATHOM_SITE_ID = ""                  # Fathom Analytics Site ID, e.g. "ABCDEFGH". Empty = no analytics script on any page.

V = "20261129b"                      # cache-buster for css/js

# ---- Early-access form wiring: the ONLY place to change when beehiiv is ready -------------------------------
# provider: "none" (preview: shows "not connected yet", sends nothing) | "relay" (POST JSON to FORM_ENDPOINT)
#           | "beehiiv-embed" (swap in beehiiv's embed script from EMBED_SRC)
FORM_CONFIG = {
    "provider": "none",
    "FORM_ENDPOINT": "",             # e.g. https://mbb-signup.<account>.workers.dev  (relay that calls the beehiiv API)
    "EMBED_SRC": "",                 # e.g. the src of beehiiv's embed <script> (Subscribers > Subscribe forms > Get embed code)
    "THANKS_URL": "thanks/",
}

CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
DASH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 12h12"/></svg>'
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CLOCK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
INFO = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>'
ALERT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5h.01"/></svg>'

def svg(p, s=20): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
def ic(p): return f'<div class="ico">{svg(p)}</div>'
I = {
 "long": '<path d="M4 6h16M4 10h16M4 14h10M4 18h7"/>',
 "trust": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "ugly": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 14h3"/>',
 "bluf": '<path d="M4 5h16"/><path d="M4 10h10M4 14h12M4 18h8"/>',
 "src": '<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
 "vis": '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
 "tpl": '<path d="M12 3 3 8l9 5 9-5z"/><path d="m3 13 9 5 9-5"/>',
 "date": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
 "page": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "in": '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 19h16"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "share": '<path d="M12 3v12M7 8l5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}
MARK = '<svg width="18" height="22" viewBox="0 0 13 16" aria-hidden="true"><rect x="0.75" y="0.75" width="11.5" height="14.5" rx="1.6" fill="none" stroke="#fff" stroke-width="1.3"/><rect x="3" y="3.2" width="7" height="1.7" rx="0.6" fill="#efb98f"/><rect x="3" y="7" width="7" height="0.9" rx="0.4" fill="#9aa0c4"/><rect x="3" y="9.4" width="5" height="0.9" rx="0.4" fill="#9aa0c4"/></svg>'

# ---- sample briefs (facts and sources as published on each sample) ----
SAMPLES = [
 ("executive", "Executive", "free", "EU AI Act: what the new timeline means",
  "A board-memo brief on the EU AI Act (the European Union's artificial intelligence law) after the July 2026 AI Omnibus: bottom line, key-date timeline, exposure meters, three options with a recommendation.",
  "Sources: EU AI Act Service Desk, EUR-Lex (Reg. 2026/1744), Council of the EU, European Commission. Costs are illustrative.", "2026-11-25", False),
 ("family", "Family", "pro", "Flying soon? Check your ID first",
  "A plain-English fridge sheet: REAL ID at airport security, a yes/no flow, and the $45 TSA (Transportation Security Administration) ConfirmID option for travelers without one.",
  "Sources: TSA.gov (REAL ID, ConfirmID), DHS (Department of Homeland Security) Thanksgiving travel release, 2026-11-24.", "2026-11-25", False),
 ("team", "Team", "pro", "Web &amp; Digital Team Weekly",
  "A weekly operations dashboard: KPI (key performance indicator) tiles, launch burn-up, kanban lanes, deadline strip and one ask of leadership.",
  "Team names and numbers are sample data, labeled on the page. Holiday date: OPM (U.S. Office of Personnel Management).", "2026-11-25", True),
 ("small-business", "Small Business", "pro", "Winter Weather Plan",
  "A community notice for a small organization: the 2026–27 winter outlook, one cancel rule, volunteer sign-up roles and key dates.",
  "Sources: NOAA (National Oceanic and Atmospheric Administration) winter outlook, National Weather Service, Ready.gov, CDC (Centers for Disease Control and Prevention), CPSC (Consumer Product Safety Commission). Organization name is a sample.", "2026-11-25", False),
 ("classroom", "Classroom", "pro", "Real or AI? Check that image",
  "A media-literacy worksheet for grades 7–12: goals, key words, a three-step Source / Search / Look check, and an exit ticket.",
  "Sources: Google (SynthID Detector), News Literacy Project via TCEA (Texas Computer Education Association), EU AI Act Service Desk.", "2026-11-25", False),
 ("year-in-review", "Year in Review · Team family", "pro", "2026 Year in Review",
  "An annual review for a team and its leaders: the year in numbers, wins by month, top three accomplishments, a goals scorecard, shout-outs and what's next.",
  "Team, people and numbers are sample data, labeled on the page as illustrative.", "2026-11-27", True),
 ("creative-bio", "Creative Bio · Executive family", "pro", "Dorothea Lange, documentary photographer",
  "A brief on a person: portrait, bottom line, a career timeline from 1895 to 1966, five signature photographs, how she worked, four numbers and where to see more. Reusable for any artist, creator, speaker or guest.",
  "Sources: Library of Congress (LOC) catalog records and Farm Security Administration (FSA) collection rights page, Wikipedia, The Met, Oakland Museum of California. All photographs are U.S. government works in the public domain, via the LOC.", "2026-11-29", False),
]
SAMPLE = {s[0]: s for s in SAMPLES}

FAMILIES = [
 {"k": "executive", "n": "Executive", "b": "free", "f": "For leaders who have 90 seconds and a decision to make.", "c": ["BLUF box", "Timeline", "Option cards", "Decision line"]},
 {"k": "team", "n": "Team", "b": "pro", "f": "For weekly status your team will actually read.", "c": ["KPI tiles", "Burn-up chart", "Kanban lanes", "Deadlines"]},
 {"k": "small-business", "n": "Small Business", "b": "pro", "f": "For notices and plans customers and members act on.", "c": ["Illustrated header", "Role cards", "Calendar dates", "Sign-up boxes"]},
 {"k": "family", "n": "Family", "b": "pro", "f": "For plain-English how-tos anyone can follow.", "c": ["Numbered steps", "Yes/no flow", "Key numbers"]},
 {"k": "classroom", "n": "Classroom", "b": "pro", "f": "For lessons that teach one skill well.", "c": ["Goals", "Vocabulary chips", "3-step check", "Exit ticket"]},
]

NAV = [("templates/", "Templates"), ("samples/", "Samples"), ("how-it-works/", "How it works"), ("pricing/", "Pricing"), ("faq/", "FAQ")]

# ------------------------------------------------------------------------------------------------------------
def li(x, ok=True): return f'<li class="{"" if ok else "no"}">{CHECK if ok else DASH}<span>{x}</span></li>'

ORG = {"@type": "Organization", "@id": SITE + "#org", "name": "One to Better", "url": SITE,
       "logo": {"@type": "ImageObject", "url": SITE + "apple-touch-icon.png", "width": 180, "height": 180},
       "brand": {"@type": "Brand", "name": "Make Better Briefs"}}
WEBSITE = {"@type": "WebSite", "@id": SITE + "#website", "name": "Make Better Briefs", "url": SITE, "inLanguage": "en",
           "description": "A tool in early access for making one-page briefs with the bottom line up front and a source on every fact.",
           "publisher": {"@id": SITE + "#org"}}
APP = {"@type": "SoftwareApplication", "@id": SITE + "#app", "name": "Make Better Briefs", "url": SITE,
       "applicationCategory": "BusinessApplication", "operatingSystem": "Web browser",
       "description": "A web tool, in early access and not yet released, that turns a topic, a link or notes into a one-page brief with the bottom line up front and a source on every fact.",
       "publisher": {"@id": SITE + "#org"}, "releaseNotes": "Early access. Not yet released; prices below are planned launch prices and nothing is for sale.",
       "offers": [
         {"@type": "Offer", "name": "Free (planned)", "price": "0", "priceCurrency": "USD", "description": "Planned launch plan, not on sale yet: 3 briefs a month, Executive template, PDF export."},
         {"@type": "Offer", "name": "Pro (planned)", "price": "8", "priceCurrency": "USD", "description": "Planned launch price per month, not on sale yet ($72 a year planned): all templates, unlimited briefs (fair use), PDF and PNG, no footer."},
         {"@type": "Offer", "name": "Team (planned)", "price": "24", "priceCurrency": "USD", "description": "Planned launch price per month for up to 5 people, not on sale yet: everything in Pro plus a shared brand kit and library."}]}

def ld_graph(slug, title, desc, crumbs, extra):
    url = BASE + slug
    wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en",
          "isPartOf": {"@id": SITE + "#website"}, "dateModified": BUILD_DATE}
    g = [ORG, WEBSITE, wp]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}]
        for i, (n, u) in enumerate(crumbs):
            items.append({"@type": "ListItem", "position": i + 2, "name": n, "item": SITE + u})
        g.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items})
        wp["breadcrumb"] = {"@id": url + "#breadcrumb"}
    g += extra or []
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/") + '</script>\n'

def page_name(slug):
    return {"": "home", "404.html": "404"}.get(slug, slug.strip("/").replace("/", "-"))

def page(slug, title, desc, body, *, R=None, A=None, scripts="", body_attrs="", head_extra="", crumbs=None, ld=None):
    depth = slug.count("/")
    R = R if R is not None else "../" * depth
    A = A if A is not None else R + ASSET_REL
    url = BASE + slug
    navl = "".join(f'<li><a href="{R}{h}"{" aria-current=\"page\"" if slug.startswith(h) else ""}>{t}</a></li>' for h, t in NAV)
    mnav = "".join(f'<a href="{R}{h}"{" aria-current=\"page\"" if slug.startswith(h) else ""}>{t}</a>' for h, t in NAV + [("about/", "About")])
    robots = ('<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else
              '<meta name="robots" content="noindex">\n' if slug in ("404.html", "early-access/thanks/") else "")
    ea_cur = ' aria-current="page"' if slug.startswith("early-access") else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Make Better Briefs">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Make Better Briefs: one-page brief, every fact sourced, ready to share. Sample briefs fanned out.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="theme-color" content="#141831">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<link rel="preload" href="{R}fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}styles.css?v={V}">
{f'<meta name="google-site-verification" content="{GSC_VERIFICATION}">' + chr(10) if GSC_VERIFICATION else ""}{f'<script src="https://cdn.usefathom.com/script.js" data-site="{FATHOM_SITE_ID}" defer></script>' + chr(10) if FATHOM_SITE_ID else ""}
{ld_graph(slug, title, desc, crumbs, ld) if slug != "404.html" else ""}{head_extra}</head>
<body data-page="{page_name(slug)}"{body_attrs}>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="{R}">{MARK} Make Better Briefs</a>
  <nav aria-label="Main"><ul>{navl}</ul></nav>
  <a class="btn btn-primary btn-sm nav-cta" href="{R}early-access/"{ea_cur}>Get early access</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><svg class="i-open" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="i-close" style="display:none" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
</div>
<nav class="mnav" id="mnav" aria-label="Menu" hidden><div class="wrap" style="padding:0">{mnav}<a class="btn btn-primary" href="{R}early-access/">Get early access</a></div></nav>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="top">
    <div class="fb"><a class="brand" href="{R}">{MARK} Make Better Briefs</a><p>One-page briefs with the bottom line first and a source under every fact. A One to Better project.</p><a class="btn btn-primary btn-sm" href="{R}early-access/">Get early access</a></div>
    <div><h2>Product</h2><ul><li><a href="{R}templates/">Templates</a></li><li><a href="{R}samples/">Sample briefs</a></li><li><a href="{R}how-it-works/">How it works</a></li><li><a href="{R}pricing/">Planned pricing</a></li></ul></div>
    <div><h2>About</h2><ul><li><a href="{R}about/">About</a></li><li><a href="{R}faq/">FAQ</a></li><li><a href="{R}early-access/">Early access</a></li></ul></div>
    <div><h2>Legal</h2><ul><li><a href="{R}privacy/">Privacy (draft)</a></li><li><a href="{R}terms/">Terms (draft)</a></li></ul></div>
  </div>
  <div class="base"><span>Early access preview · built {BUILD_DATE} · Nothing is for sale yet; prices shown are planned.</span><span>© 2026 One to Better</span></div>
</div></footer>
<dialog class="lbox" id="lightbox" aria-label="Sample brief, full size"><button class="close" type="button" aria-label="Close">×</button><div class="lb"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" width="1100" height="1423"></div><p class="lbcap"><span></span><a href="#" target="_blank" rel="noopener">Open the PDF</a></p></dialog>
<script src="{R}site.js?v={V}" defer></script>
{scripts}
</body>
</html>'''

def phero(R, crumb, eyebrow, h1, sub, cta=""):
    return f'''<section class="phero"><div class="stars"></div><div class="wrap">
  <p class="crumb"><a href="{R}">Home</a> &nbsp;›&nbsp; {crumb}</p>
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="sub">{sub}</p>{cta}
  <p class="upd">Updated <time datetime="{BUILD_DATE}">{BUILD_DATE}</time></p>
</div></section>'''

def closing(R, h2="Help shape the first version.", p="Tell us who you brief and the first brief you'd make. Early-access members get the first invitations to try it."):
    return f'''<section class="closing"><div class="wrap">
  <h2>{h2}</h2>
  <p>{p}</p>
  <a class="btn btn-primary" href="{R}early-access/">Get early access</a>
</div></section>'''

def sample_card(k, R, A, size=""):
    k, t, b, title, cap, src, made, sd = SAMPLE[k]
    pdf = f"{A}pdf/mbb-sample-{k}.pdf"
    plain = H.unescape(title)
    sdb = '<span class="badge sd">Sample data</span>' if sd else ""
    return f'''<article class="sample {size}" id="{k}">
  <button class="thumb" type="button" data-full="{A}samples/{k}.webp" data-title="{H.escape(plain)}" data-pdf="{pdf}" aria-label="View the {H.escape(plain)} sample full size">
    <span class="badge {b}">{"Free" if b == "free" else "Pro"}</span>{sdb}
    <img src="{A}samples/{k}-thumb.webp" alt="{t} template sample one-page brief: {H.escape(plain)}" loading="lazy" width="560" height="725">
  </button>
  <div class="body">
    <div class="tpl">{t} template</div>
    <h3>{title}</h3>
    <p>{cap}</p>
    <p class="src">{src} As of {made}.</p>
    <div class="act"><button class="btn btn-line btn-sm" type="button" data-full="{A}samples/{k}.webp" data-title="{H.escape(plain)}" data-pdf="{pdf}">View full size</button><a class="btn btn-line btn-sm" href="{pdf}" target="_blank" rel="noopener">Open PDF<span class="sr"> of {H.escape(plain)}</span></a></div>
  </div>
</article>'''

STEPS4 = [("01", "Input", "Bring a topic", "A topic, a link or your notes."),
          ("02", "Template", "Pick who's reading", "Five template families, each built for one kind of reader."),
          ("03", "Brief", "Get a one-page brief", "The bottom line first, visuals instead of paragraphs, and a source on every fact."),
          ("04", "Share", "Export and send", "Download a PDF (PNG on Pro), ready to print or email.")]

def status_board():
    ready = ["Five template families, designed and tested on real topics", "Seven sample briefs you can open as PDFs", "This website and the early-access list"]
    nxt = ["The brief maker: type a topic, get a sourced draft", "Editing every word before you export", "Choosing a template by who's reading"]
    later = ["Accounts and sign-in", "PNG export, your logo and colors", "Team brand kit and shared library", "Paid plans"]
    col = lambda cls, h, items, icn: f'<div class="stcol {cls}"><h3><span class="dotc {cls}"></span>{h}</h3><ul>{"".join(f"<li>{icn}<span>{x}</span></li>" for x in items)}</ul></div>'
    return f'<span class="asof">Status as of {BUILD_DATE}</span><div class="status">{col("ready", "Ready now", ready, CHECK)}{col("next", "Next", nxt, CLOCK)}{col("later", "Later", later, DASH)}</div>'

# ============================================================================================================
AR2550 = "https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN42124-AR_25-50-007-WEB-13.pdf"
GLOSSARY = [
 ("One-page brief", "A single page that explains one topic for one reader: the main point first, then the few facts that support it, each with its source."),
 ("BLUF (bottom line up front)", f'Putting the main point at the very start. The U.S. Army’s correspondence rules name it one of two essential requirements of Army writing (<a href="{AR2550}" rel="noopener">AR 25-50, para. 1-38b</a>).'),
 ("Source footer", "A list at the bottom of the brief that links each fact to the page it came from."),
 ("Unverified flag", "A visible mark on any claim that couldn’t be checked against a source. Unchecked claims are flagged or left out."),
]
def glossary_ld():
    import re
    return {"@type": "DefinedTermSet", "@id": SITE + "#glossary", "name": "Make Better Briefs glossary",
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": n, "description": re.sub(r"<[^>]+>", "", d)} for n, d in GLOSSARY]}
def glossary_html():
    return '<dl class="gloss">' + "".join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d in GLOSSARY) + '</dl>'

def compare_html():
    rows = [("What you get", "Text, shaped by your prompts", "A designed one-page brief, ready to send"),
            ("Sources", "Depends on the tool and the prompt; you check them", "A source on every fact, listed in a footer; unchecked claims flagged"),
            ("Layout", "You format it yourself", "A template picked by who's reading: timelines, steps, options"),
            ("Length", "Varies with the answer", "Always a one-page brief"),
            ("Dates", "Often relative or missing", "Real dates, plus the date it was true as of")]
    body = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    return f'<div class="compare"><table><caption class="sr">General chat assistant compared with Make Better Briefs</caption><thead><tr><th scope="col"><span class="sr">Aspect</span></th><th scope="col">General chat assistant</th><th scope="col">Make Better Briefs (planned)</th></tr></thead><tbody>{body}</tbody></table></div>'

def home():
    R, A = "", ASSET_REL
    order = ["executive", "family", "team", "classroom", "small-business", "year-in-review"]
    def track(seq):
        sheets = "".join(f'<div class="sheet"><img src="{A}samples/{k}-thumb.webp" alt="" width="560" height="724" decoding="async"></div>' for k in seq)
        return f'<div class="col"><div class="track">{sheets}{sheets}</div></div>'
    cols = track(order[:5]) + track(["year-in-review", "classroom", "executive", "small-business", "family"]) + track(["team", "small-business", "family", "year-in-review", "executive"])
    steps = "".join(f'<div class="step"><div class="n">{n}</div><div class="tag">{tg}</div><h3>{h}</h3><p>{p}</p></div>' for n, tg, h, p in STEPS4)
    feats = [("bluf", "Bottom line up front", "The answer and the ask, before any detail."), ("src", "A source on every fact", "Listed in a sources footer you can click."),
             ("vis", "Visual-first layouts", "Timelines, meters and steps, not walls of text."),
             ("date", "Clear dates", "Real dates, never “last Tuesday”."), ("page", "One-page brief, by design", "Letter size, never a second sheet."),
             ("flag", "Flags the unverified", "Anything that couldn’t be checked is marked or left out.")]
    fcards = "".join(f'<div class="card">{ic(I[k])}<h3>{h}</h3><p>{p}</p></div>' for k, h, p in feats)
    body = f'''<section class="hero"><div class="stars"></div><div class="wrap">
  <div>
    <p class="eyebrow">Early access · by One to Better</p>
    <h1>One-page brief. <em>Every fact sourced.</em> Ready to share.</h1>
    <p class="sub">Make Better Briefs is a tool, now in early access, that turns a topic, a link or your notes into a clear, visual one-page brief, with the bottom line up front and a source on every fact.</p>
    <div class="cta"><a class="btn btn-primary" href="early-access/">Get early access</a><a class="btn btn-ghost" href="samples/">See sample briefs</a></div>
    <p class="fine">Nothing to buy yet. Early access is free; unsubscribe anytime.</p>
  </div>
  <div class="drift" aria-hidden="true">
    <div class="clip"><div class="stage">{cols}</div></div>
    <div class="beam"></div>
    <div class="srcchips" id="srcchips"></div>
  </div>
  <button class="driftpause" id="driftpause" type="button" aria-pressed="false">Pause motion</button>
</div></section>

<section class="sec" id="what"><div class="wrap two top">
  <div class="head" style="margin:0"><p class="eyebrow">Definitions</p><h2>What is a one-page brief?</h2><p>A one-page brief explains one topic for one reader on a single page: the main point first, then the few facts that support it, each with its source. Here are the terms we use.</p></div>
  {glossary_html()}
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="head"><p class="eyebrow">The problem</p><h2>Why do most summaries fail?</h2><p>Most information is too long, too vague or too hard to trust to pass on.</p></div>
  <div class="cards">
    <div class="card">{ic(I["long"])}<h3>Too long to read</h3><p>Reports, threads and videos bury the point.</p></div>
    <div class="card">{ic(I["trust"])}<h3>Hard to trust</h3><p>AI (artificial intelligence) summaries often skip the sources.</p></div>
    <div class="card">{ic(I["ugly"])}<h3>Awkward to share</h3><p>Copy-pasted notes rarely look ready to send.</p></div>
  </div>
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="head"><p class="eyebrow">How it will work</p><h2>How will Make Better Briefs work?</h2><p>You bring a topic, pick who's reading, and get a sourced one-page brief to export. The brief maker is being built; the samples show the finished result today.</p></div>
  <div class="steps">{steps}</div>
  <a class="more" href="how-it-works/">How it works, and what's built so far {ARROW}</a>
</div></section>

<section class="sec tint"><div class="wrap">
  <div class="head"><p class="eyebrow">Sample briefs</p><h2>What does a finished brief look like?</h2><p>Like these: real topics, real sources, a one-page brief each. Open any sample full size or as a PDF. The Executive template is planned for the Free plan; the others for Pro and Team.</p></div>
  <div class="gal">{sample_card("executive", R, A)}{sample_card("family", R, A)}{sample_card("year-in-review", R, A)}</div>
  <a class="more" href="samples/">See all seven samples {ARROW}</a>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head"><p class="eyebrow">Built into every template</p><h2>What does every brief include?</h2><p>Six things, on every template, whatever the topic.</p></div>
  <div class="cards six">{fcards}</div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="head"><p class="eyebrow">Compared</p><h2>How is it different from ChatGPT?</h2><p>ChatGPT, Claude and Gemini are general assistants that can write a summary when you ask. Make Better Briefs will use AI too, but for one job only: a designed, sourced one-page brief, without writing a prompt or laying out the page yourself.</p></div>
  {compare_html()}
</div></section>

<section class="sec"><div class="wrap">
  <div class="head"><p class="eyebrow">Who it’s for</p><h2>Who is it for?</h2><p>Anyone who has to explain something in a one-page brief.</p></div>
  <div class="cards five">
    <div class="card"><h3>Managers</h3><p>Briefing their boss or a board.</p></div>
    <div class="card"><h3>Teachers and students</h3><p>Lessons, reading and research, made clear.</p></div>
    <div class="card"><h3>Small business owners</h3><p>Notices, plans and updates people act on.</p></div>
    <div class="card"><h3>Families</h3><p>Sorting out a big decision: benefits, a move, a medical plan.</p></div>
    <div class="card"><h3>Creators</h3><p>Turning research into something shareable.</p></div>
  </div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="head"><p class="eyebrow">Where it stands</p><h2>Can I use it today?</h2><p>Not yet. The templates and sample briefs are ready; the self-serve brief maker is next. Here's the honest status.</p></div>
  {status_board()}
</div></section>

<section class="sec" style="background:#efeaf2"><div class="wrap">
  <div class="head"><span class="planned">Planned launch pricing · not on sale</span><h2>How much will it cost?</h2><p>Free to start, with paid plans planned at $8 a month for Pro and $24 a month for Team. Nothing is for sale yet.</p></div>
  <div class="minip">
    <div class="mp"><h3 class="t">Free</h3><div class="p">$0</div><p class="d">3 briefs a month, Executive template, PDF.</p></div>
    <div class="mp pop"><h3 class="t">Pro</h3><div class="p">$8 <small>a month</small></div><p class="d">All templates, no footer, PDF and PNG. Or $72 a year.</p></div>
    <div class="mp"><h3 class="t">Team</h3><div class="p">$24 <small>a month</small></div><p class="d">Everything in Pro for up to 5 people, plus a shared brand kit.</p></div>
  </div>
  <a class="more" href="pricing/">See planned pricing {ARROW}</a>
</div></section>
{closing(R)}'''
    return page("", "Make Better Briefs · One-page brief. Every fact sourced.",
                "Make Better Briefs turns a topic, a link or notes into a visual one-page brief with the bottom line up front and a source on every fact. In early access.",
                body, ld=[APP, glossary_ld()])


FC = {"executive": "#5b4c8a", "team": "#2a64c9", "small-business": "#b5652f", "family": "#1e8559", "classroom": "#c2392f"}
FN = {"executive": "Executive", "team": "Team", "small-business": "Small Business", "family": "Family", "classroom": "Classroom"}
THUMB = {"Decision memo": "executive", "Weekly team status": "team", "Weather & closure plan": "small-business", "Step-by-step how-to": "family", "Skill lesson": "classroom", "Year in Review": "year-in-review", "Creative Bio": "creative-bio"}
def catalog_html(cat, R, A):
    out = []
    for i, f in enumerate(cat["fields"]):
        cards = []
        for n, d, fam, st in f["t"]:
            k = THUMB.get(n); has = k and st != "planned"
            th = (f'<img src="{A}samples/{k}-thumb.webp" alt="" loading="lazy" decoding="async" width="560" height="724">' if has else
                  f'<div class="wf" style="--fc:{FC[fam]}" aria-hidden="true"><i class="h"></i><i class="b"></i><div class="g"><b></b><b></b><b></b></div><i></i><i style="width:80%"></i><i style="width:60%"></i></div>')
            inner = f'<div class="th">{th}</div><div class="bd"><h4>{H.escape(n)}</h4><p>{H.escape(d)}</p><div class="meta"><span class="famt">{FN[fam]} family</span><span class="st {st}">{st.upper()}</span></div></div>'
            cards.append(f'<a class="tc" href="{R}samples/#{k}" aria-label="{H.escape(n)}: open the sample">{inner}</a>' if has else f'<article class="tc">{inner}</article>')
        out.append(f'<section class="tfield" data-field="{i}" aria-labelledby="tf-{f["id"]}"><h3 class="tfh" id="tf-{f["id"]}">{H.escape(f["name"])} <small>{len(f["t"])}</small></h3><div class="tgrid">{"".join(cards)}</div></section>')
    return "".join(out)

def templates():
    R = "../"; A = R + ASSET_REL
    cat = json.load(open(os.path.join(HERE, "data", "template-catalog.json")))
    nfields = len(cat["fields"]); ntpl = sum(len(f["t"]) for f in cat["fields"])
    fam = "".join(f'''<a class="fcard" data-k="{x["k"]}" href="{R}samples/#{x["k"]}"><div class="pv"><span class="badge tb {x["b"]}">{x["b"].upper()}</span><img src="{A}samples/{x["k"]}-thumb.webp" alt="" loading="lazy" width="560" height="724"></div><div class="bd"><h3>{x["n"]}</h3><p class="for">{x["f"]}</p><div class="chips">{"".join(f"<span>{c}</span>" for c in x["c"])}</div><span class="go">Open the sample →</span></div></a>''' for x in FAMILIES)
    pills1 = "".join(f'<button type="button" class="pill" aria-pressed="false" data-r="{k}">{t}</button>' for k, t in [("executive", "My boss or a board"), ("team", "My team"), ("small-business", "Customers or members"), ("family", "Family and friends"), ("classroom", "Students or trainees")])
    pills2 = "".join(f'<button type="button" class="pill" aria-pressed="false" data-r="{k}">{t}</button>' for k, t in [("executive", "Decide"), ("team", "Stay on track"), ("small-business", "Show up or sign up"), ("family", "Follow the steps"), ("classroom", "Learn a skill")])
    pins = [("right:3%;top:1%", 1), ("left:-3%;top:28%", 2), ("right:-3%;top:40%", 3), ("left:-3%;top:68%", 4), ("right:-3%;top:82%", 5), ("left:-3%;top:93%", 6)]
    pinhtml = "".join(f'<span class="pin" style="{p}" aria-hidden="true">{n}</span>' for p, n in pins)
    parts = [("Dated, so it can't go stale quietly", "The date it was true as of sits at the top."), ("Bottom line up front", "The answer and the ask in two sentences, before any detail."),
             ("A picture does the explaining", "Timelines, meters and steps instead of paragraphs."), ("Options side by side", "Cost and risk on the same scale, with one marked as the pick."),
             ("One clear next step", "What the reader decides or does this week."), ("Sources you can click", "Every fact traces to a page, listed in the footer.")]
    parthtml = "".join(f'<li><span class="n" aria-hidden="true">{i+1}</span><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(parts))
    body = f'''<section class="thero"><div class="stars"></div><div class="wrap hgrid">
  <div>
    <p class="crumb"><a href="{R}">Home</a> &nbsp;›&nbsp; Templates</p>
    <h1>Start from who's reading. <em>We'll pick the shape.</em></h1>
    <p class="sub">Make Better Briefs has five template families, one for each kind of reader: Executive, Team, Small Business, Family and Classroom. Each puts the bottom line first and a source under every fact.</p>
    <div class="finder" id="finder">
      <fieldset><legend>Who's reading?</legend><div class="q">{pills1}</div></fieldset>
      <fieldset><legend>They need to…</legend><div class="q">{pills2}</div></fieldset>
      <p class="match" id="match" aria-live="polite">Tap one and the right template comes forward.</p>
    </div>
  </div>
  <div class="deck" id="deck" role="group" aria-label="Template samples">
    <div class="glow"></div><div class="dots" id="dots" aria-hidden="true"></div>
    <button class="pause" id="deckpause" type="button" aria-pressed="false">Pause</button>
    <div class="tagc" id="tagc" aria-live="polite"></div>
  </div>
</div></section>

<section class="sec" id="families-list"><div class="wrap">
  <div class="head"><p class="eyebrow">Template families</p><h2>Which template should I use?</h2><p>Pick by who's reading: Executive for leaders deciding, Team for weekly status, Small Business for notices people act on, Family for step-by-step how-tos, Classroom for teaching one skill. Each card opens its real sample. Executive is planned for the Free plan; the other four for Pro and Team.</p></div>
  <div class="fam" id="fam">{fam}</div>
</div></section>

<section class="sec white"><div class="wrap anat">
  <div class="sheetwrap">
    <img src="{A}samples/executive.webp" alt="The Executive sample brief on the EU AI Act, with six numbered callouts matching the list beside it" loading="lazy" width="1100" height="1423">
    {pinhtml}
  </div>
  <div>
    <div class="head"><p class="eyebrow">Anatomy of a brief</p><h2>What's in a one-page brief?</h2><p>Six parts, in every template, whatever the topic.</p></div>
    <ol class="parts">{parthtml}</ol>
  </div>
</div></section>

<section class="sec" id="browse"><div class="wrap">
  <div class="head"><p class="eyebrow">Browse by field</p><h2>What templates are planned?</h2><p>{ntpl} template ideas across {nfields} fields, each built on one of the five families. Ready and New ones have a real sample you can open; Planned ones are on our list and not built yet.</p></div>
  <div class="fields" id="fields" role="group" aria-label="Fields" hidden></div>
  <p class="sr" id="tlive" aria-live="polite"></p>
  <div id="tgrid">{catalog_html(cat, R, A)}</div>
  <p class="legend"><span><span class="st ready">READY</span> sample you can open</span><span><span class="st new">NEW</span> newest, sample you can open</span><span><span class="st planned">PLANNED</span> on the list</span><a href="{R}early-access/?ref=template-request">Ask for a template →</a></p>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="head"><p class="eyebrow">In every template</p><h2>What does every template include?</h2><p>The fine print, built in. Plan features are planned for launch.</p></div>
  <div class="promise">
    <div><b>One-page brief, always</b><span>Letter size, never a second sheet.</span></div>
    <div><b>Sourced or left out</b><span>No source, no fact.</span></div>
    <div><b>Plain words</b><span>Acronyms spelled out the first time.</span></div>
    <div><b>Your look</b><span>Logo and colors on Pro.</span></div>
    <div><b>Ready to send</b><span>PDF on Free, PDF and PNG on Pro.</span></div>
  </div>
</div></section>
{closing(R, "Pick a family. Bring a topic.", "Join early access and tell us the first brief you'd make.")}
<script type="application/json" id="families">{json.dumps(FAMILIES)}</script>'''
    return page("templates/", "Templates for one-page briefs · Make Better Briefs",
                f"Five template families for five kinds of reader, plus {ntpl} template ideas across {nfields} fields. Every one-page brief puts the bottom line first and a source under every fact.",
                body, scripts=f'<script src="{R}templates.js?v={V}" defer></script>', body_attrs=f' data-assets="{A}" data-samples="{R}samples/"', crumbs=[("Templates", "templates/")],
                ld=[{"@type": "ItemList", "name": "Make Better Briefs template families", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["n"] + " template", "description": x["f"], "url": SITE + "samples/#" + x["k"]} for i, x in enumerate(FAMILIES)]}])

def samples():
    R = "../"; A = R + ASSET_REL
    cards = "".join(sample_card(s[0], R, A) for s in SAMPLES)
    body = phero(R, "Samples", "Sample briefs", "Seven sample briefs. <em>Open any of them.</em>",
                 "These are seven finished one-page briefs made with our templates, one per template family plus a Year in Review and a Creative Bio. Five cover real topics with sources; two use sample team data, labeled on the page.") + f'''
<section class="sec tint"><div class="wrap">
  <div class="head"><h2>Which sample briefs can I open?</h2><p>All seven, full size or as a PDF: Executive, Family, Team, Small Business, Classroom, Year in Review and Creative Bio.</p></div>
  <div class="gal">{cards}</div>
  <p class="note">Samples dated as shown and checked against their sources on that date; facts can change after. Illustrations were generated for each template, except Creative Bio, which uses public-domain Library of Congress photographs. Sample names and numbers are labeled on each page.</p>
</div></section>
{closing(R, "Want one of these for your own topic?", "The brief maker isn't open yet. Join early access and tell us what you'd brief first.")}'''
    return page("samples/", "Sample one-page briefs · Make Better Briefs",
                "Seven sample one-page briefs (Executive, Family, Team, Small Business, Classroom, Year in Review and Creative Bio), each with its sources. View full size or download the PDF.", body,
                crumbs=[("Samples", "samples/")],
                ld=[{"@type": "ItemList", "name": "Sample one-page briefs", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "DigitalDocument", "name": H.unescape(x[3]), "encodingFormat": "application/pdf", "url": SITE + "assets/pdf/mbb-sample-" + x[0] + ".pdf", "dateModified": x[6], "description": x[4]}} for i, x in enumerate(SAMPLES)]}])

def how():
    R = "../"; A = R + ASSET_REL
    flow = [("in", "Topic in", "A topic, a link or your notes."), ("search", "Facts with sources", "Each fact keeps the page it came from."),
            ("tpl", "Template by reader", "Boss, team, members, family or class."), ("page", "One-page brief", "Bottom line first, visuals, a sources footer."),
            ("share", "Export", "PDF to print or send (PNG on Pro).")]
    flowh = "".join(f'<div class="fs"><div class="ic">{svg(I[k], 24)}</div><div><span class="n">{i+1:02d}</span><b>{h}</b><span>{p}</span></div></div>' for i, (k, h, p) in enumerate(flow))
    det = [("Bring a topic", "Type a topic, paste a link, or drop in your notes. One subject per brief keeps it to a one-page brief."),
           ("Sources first", "Facts come from pages that can be opened and checked, and each one keeps its link. Anything that can't be confirmed is marked unverified or left out."),
           ("Pick by reader", "Choose who's reading and what they need to do: decide, stay on track, show up, follow steps or learn a skill. That picks the template family."),
           ("Read it in a minute", "The brief opens with the bottom line, then shows the detail as timelines, meters, steps or options. Dates are real dates."),
           ("Edit, then export", "The plan: change any word or section, then export a PDF, or PNG on Pro. The footer lists every source.")]
    deth = "".join(f'<div class="card"><h3><span class="n">{i+1:02d}</span>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(det))
    body = phero(R, "How it works", "How it works", "A topic goes in. <em>A sourced one-page brief comes out.</em>",
                 "Make Better Briefs will take a topic, a link or notes, find facts with sources, and lay them out as a one-page brief for the reader you pick. Below is the process, and a plain account of what exists today.") + f'''
<section class="sec"><div class="wrap">
  <div class="head"><p class="eyebrow">The flow</p><h2>How does Make Better Briefs work?</h2><p>Five steps: topic in, facts with sources, template by reader, one-page brief, export.</p></div>
  <div class="flow">{flowh}</div>
</div></section>

<section class="sec tight"><div class="wrap">
  <div class="head"><p class="eyebrow">Step by step</p><h2>What happens at each step?</h2></div>
  <div class="detail">{deth}<div class="card" style="background:linear-gradient(160deg,var(--night),var(--plum));color:#fff;border:0"><h3 style="color:#fff">See the result</h3><p style="color:rgba(255,255,255,.85)">Every sample brief on this site follows these steps.</p><a class="more" style="color:var(--glow)" href="{R}samples/">Open the samples {ARROW}</a></div></div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="head"><p class="eyebrow">Where it stands</p><h2>What's built and what's coming?</h2><p>The templates and samples are real. The self-serve brief maker is not open yet; that's what early access is for.</p></div>
  {status_board()}
</div></section>

<section class="sec"><div class="wrap two">
  <div><p class="eyebrow" style="color:var(--accent2)">Why sources matter</p><h2>Why does every fact need a source?</h2><p class="lead">Because confident isn't the same as correct. AI tools can write fluent text that is wrong. A source under every fact lets your reader check a claim in one click, and lets you stand behind the page you send.</p></div>
  <div class="aboutimg"><img src="{A}hero.webp" alt="A printed one-page brief with charts on a wooden desk beside a coffee cup and a closed laptop" loading="lazy" width="1584" height="672"></div>
</div></section>
{closing(R)}'''
    return page("how-it-works/", "How it works · Make Better Briefs",
                "How Make Better Briefs turns a topic into a sourced one-page brief, step by step, and an honest status of what is built and what is coming.", body,
                crumbs=[("How it works", "how-it-works/")])

def pricing():
    R = "../"
    body = phero(R, "Pricing", "Planned launch pricing", "Simple plans, <em>planned for launch.</em>",
                 "Make Better Briefs is planned to launch with three plans: Free ($0), Pro ($8 a month or $72 a year) and Team ($24 a month for up to 5 people). Nothing is for sale yet, and prices may change based on what early-access members tell us.") + f'''
<section class="sec" style="background:#efeaf2"><div class="wrap">
  <div class="head"><span class="planned">Planned · not on sale yet</span><h2>How much will Make Better Briefs cost?</h2><p>Free covers 3 briefs a month with the Executive template. Pro adds every template, unlimited briefs (fair use) and your own branding. Team is Pro for up to 5 people.</p></div>
  <div class="plans">
    <div class="plan"><h3 class="tier">Free</h3><div class="for">Try it out</div><div class="price">$0</div><div class="alt"></div>
      <ul>{li("3 briefs a month")}{li("1 template: Executive (bottom line up front)")}{li("PDF export")}{li("Small “Made with Make Better Briefs” footer")}{li("Brief history", False)}</ul>
      <a class="btn btn-dark" href="{R}early-access/?plan=free">Get early access</a></div>
    <div class="plan pop"><h3 class="tier">Pro</h3><div class="for">For individuals</div><div class="price">$8 <small>a month</small></div><div class="alt">or $72 a year (save 25%)</div>
      <ul>{li("Unlimited briefs (fair use)")}{li("All templates")}{li("PDF and PNG export")}{li("No footer; your own logo and colors")}{li("Brief history")}</ul>
      <a class="btn btn-primary" href="{R}early-access/?plan=pro">Get early access</a></div>
    <div class="plan"><h3 class="tier">Team</h3><div class="for">Up to 5 people</div><div class="price">$24 <small>a month</small></div><div class="alt"></div>
      <ul>{li("Everything in Pro, for 5 people")}{li("All templates")}{li("Shared brand kit")}{li("Shared library of briefs")}</ul>
      <a class="btn btn-dark" href="{R}early-access/?plan=team">Get early access</a></div>
  </div>
  <h2 class="sub2">How do the plans compare?</h2>
  <div class="compare"><table>
    <caption class="sr">Planned plan comparison</caption>
    <thead><tr><th scope="col"><span class="sr">Feature</span></th><th scope="col">Free</th><th scope="col">Pro</th><th scope="col">Team</th></tr></thead>
    <tbody>
      <tr><th scope="row">Briefs</th><td>3 a month</td><td>Unlimited (fair use)</td><td>Unlimited (fair use)</td></tr>
      <tr><th scope="row">Templates</th><td>Executive only</td><td>All</td><td>All</td></tr>
      <tr><th scope="row">Export</th><td>PDF</td><td>PDF and PNG</td><td>PDF and PNG</td></tr>
      <tr><th scope="row">Branding</th><td>Small footer</td><td>Your logo and colors</td><td>Shared brand kit</td></tr>
      <tr><th scope="row">Library</th><td>—</td><td>Brief history</td><td>Shared library</td></tr>
      <tr><th scope="row">People</th><td>1</td><td>1</td><td>Up to 5</td></tr>
    </tbody></table></div>
  <p class="note">Prices in US dollars. Planned for launch and subject to change; nothing can be bought on this site.</p>
</div></section>

<section class="sec"><div class="wrap" style="max-width:800px">
  <div class="head"><p class="eyebrow">Pricing questions</p><h2>Common pricing questions</h2></div>
  <details><summary>Can I buy a plan now?</summary><p>No. Nothing is for sale yet. Join early access and we'll tell you when plans open.</p></details>
  <details><summary>Which template is free?</summary><p>The Executive template, with the bottom line up front. Team, Small Business, Family, Classroom and the newer templates are planned for Pro and Team.</p></details>
  <details><summary>What happens after 3 free briefs in a month?</summary><p>On the planned Free plan, you'd upgrade or wait for the next month.</p></details>
  <a class="more" href="{R}faq/">All questions {ARROW}</a>
</div></section>
{closing(R, "Tell us which plan you'd pick.", "It's one question on the early-access form, and it helps us decide what to build first.")}'''
    return page("pricing/", "Planned pricing · Make Better Briefs",
                "Planned launch pricing: Free ($0, 3 briefs a month), Pro ($8 a month or $72 a year) and Team ($24 a month for up to 5). Nothing is for sale yet.", body,
                crumbs=[("Pricing", "pricing/")], ld=[APP])

def faq():
    R = "../"
    groups = [
     ("early", "Early access", [
       ("What is early access?", "A list for people who want to try Make Better Briefs first. Join with your email and tell us who you brief. We'll email you when there's something to try, and ask what would make it more useful."),
       ("Can I buy it now?", f'No. Nothing is for sale yet. The <a href="{R}pricing/">pricing page</a> shows the plans we plan to launch with.'),
       ("Does early access cost anything?", "No. It's free, and you can unsubscribe from any email."),
       ("When will it launch?", "There's no launch date yet. Early-access members hear first."),
     ]),
     ("briefs", "The briefs", [
       ("What is a one-page brief?", "A single page that explains one topic for one reader: the main point first, then the few facts that support it, each with its source."),
       ("What does BLUF mean?", f'BLUF stands for bottom line up front: putting the main point at the very start. The U.S. Army\'s correspondence rules name it one of two essential requirements of Army writing (<a href="{AR2550}" rel="noopener">AR 25-50, para. 1-38b</a>).'),
       ("How is it different from ChatGPT?", "ChatGPT, Claude and Gemini are general assistants that can write a summary when you ask. Make Better Briefs will use AI too, but for one job: a designed one-page brief with the bottom line first, a source on every fact and unchecked claims flagged, without writing a prompt or laying out the page yourself."),
       ("Where do the facts come from?", "Every fact links to its source in the footer. Anything that couldn't be verified is marked as unverified, or left out."),
       ("Can I edit the brief?", "That's the plan: every word and section will be editable before you export."),
       ("What size is a brief?", "A one-page brief is one letter-size page. Never a second sheet."),
       ("Were the samples made by the tool?", f'The <a href="{R}samples/">samples</a> were made with our templates and checked against their sources on the date shown. The self-serve brief maker isn\'t open yet.'),
     ]),
     ("plans", "Plans", [
       ("Which template is free?", "The Executive template, with the bottom line up front. Team, Small Business, Family and Classroom are planned for Pro and Team."),
       ("What if I go over 3 free briefs?", "On the planned Free plan, you'd upgrade or wait for the next month."),
       ("Is there a plan for teams?", "Yes, Team is planned at $24 a month for up to 5 people, with a shared brand kit and library."),
     ]),
     ("privacy", "Privacy", [
       ("Is my content used to train AI?", 'Not decided yet. We haven\'t chosen the AI provider for launch. Before launch we\'ll publish which provider we use and its data terms, and say plainly whether your content is used to train AI.'),
       ("What do you do with my early-access answers?", f'We use them to email you about early access and to decide what to build first. We don\'t sell them. See the <a href="{R}privacy/">privacy draft</a>.'),
     ]),
    ]
    navh = "".join(f'<a href="#{gid}">{gt}</a>' for gid, gt, _ in groups)
    gh = "".join(f'<h2 id="{gid}">{gt}</h2>' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qs) for gid, gt, qs in groups)
    body = phero(R, "FAQ", "FAQ · Frequently asked questions", "Questions, <em>answered plainly.</em>", "Make Better Briefs is in early access: the templates and samples are ready, the brief maker isn't open, and nothing is for sale yet. Here are the answers people ask for most.") + f'''
<section class="sec"><div class="wrap faqg">
  <nav class="faqnav" aria-label="FAQ sections">{navh}</nav>
  {gh}
</div></section>
{closing(R, "Still curious?", "Join early access. The form has a box for the first brief you'd make.")}'''
    import re
    qa = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for _, _, qs in groups for q, a in qs]
    return page("faq/", "FAQ · Make Better Briefs", "Answers about Make Better Briefs: early access, where the facts come from, editing, planned plans, AI and how your answers are used.", body,
                crumbs=[("FAQ", "faq/")], ld=[{"@type": "FAQPage", "@id": SITE + "faq/#faq", "mainEntity": qa}])

def about():
    R = "../"; A = R + ASSET_REL
    body = phero(R, "About", "About", "Clear, checkable, <em>one-page briefs.</em>", "Make Better Briefs is made by One to Better, a small independent project. It exists to make briefs that are clear enough to read in a minute and checkable, because every fact shows its source.") + f'''
<section class="sec"><div class="wrap two">
  <div>
    <h2>Why does Make Better Briefs exist?</h2><p class="lead"><b>It started with a habit.</b></p>
    <p class="lead">One to Better makes one-page briefs almost every day: on work topics, new AI tools and how-tos. The same problems kept coming up. The information was too long, the sources were missing, and a wall of text didn't get read.</p>
    <p class="lead">AI makes long text cheap. It doesn't make it clear, and it doesn't make it checkable. Make Better Briefs is our attempt at both: a page a busy person can read in a minute, and trust, because every fact shows where it came from.</p>
  </div>
  <div class="aboutimg"><img src="{A}hero.webp" alt="A printed one-page brief with charts on a wooden desk beside a coffee cup and a closed laptop" width="1584" height="672"></div>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="head"><p class="eyebrow">How we work</p><h2>What rules does it follow?</h2><p>Four rules we hold ourselves to.</p></div>
  <div class="cards">
    <div class="card">{ic(I["src"])}<h3>Sourced or left out</h3><p>No source, no fact. Samples say what date they were checked.</p></div>
    <div class="card">{ic(I["bluf"])}<h3>Plain words</h3><p>Acronyms spelled out the first time. No jargon for show.</p></div>
    <div class="card">{ic(I["eye"])}<h3>Honest status</h3><p>We say what's built and what isn't. Pricing is labeled as planned.</p></div>
    <div class="card">{ic(I["chat"])}<h3>Built with early users</h3><p>Early-access answers decide which templates and features come first.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap two">
  <div><p class="eyebrow" style="color:var(--accent2)">Why early access</p><h2>Why early access?</h2><p class="lead">Because we'd rather ask than guess. Before building the full tool, we want to know who would use it and for what. If you brief anyone (a boss, a team, members, family or a class), your answer helps.</p><a class="btn btn-dark" style="margin-top:12px" href="{R}early-access/">Get early access</a></div>
  <div class="status" style="grid-template-columns:1fr"><div class="stcol ready"><h3><span class="dotc ready"></span>What we're asking</h3><ul><li>{CHECK}<span>Who you brief</span></li><li>{CHECK}<span>Which plan you'd most likely pick</span></li><li>{CHECK}<span>The first brief you'd make</span></li></ul></div></div>
</div></section>'''
    return page("about/", "About · Make Better Briefs", "Why Make Better Briefs exists: clear, checkable one-page briefs with a source on every fact. A One to Better project in early access.", body,
                crumbs=[("About", "about/")], ld=[{"@type": "AboutPage", "@id": SITE + "about/#about", "url": SITE + "about/", "about": {"@id": SITE + "#org"}}])

def early_access():
    R = "../"
    aud = [("", "Choose one (optional)"), ("leaders", "Leaders or my boss"), ("team", "My team"), ("customers", "Customers or members"), ("family", "Family"), ("students", "Students"), ("other", "Other")]
    audh = "".join(f'<option value="{v}">{t}</option>' for v, t in aud)
    plans = [("free", "Free", "$0"), ("pro", "Pro", "$8/mo"), ("team", "Team", "$24/mo"), ("not-sure", "Not sure", "")]
    planh = "".join(f'<label><input type="radio" name="plan" value="{v}"> {t}{f"<small>{p}</small>" if p else ""}</label>' for v, t, p in plans)
    preview_box = "" if FORM_CONFIG["provider"] != "none" else f'''<div class="notice" id="ea-notice">{INFO}<div><b>Early access opens soon.</b>This preview form isn't connected yet, so nothing you enter is sent or saved.</div></div>'''
    body = phero(R, "Early access", "Early access", "Try it first. <em>Help shape it.</em>",
                 "Early access is a free list for people who want to try Make Better Briefs first. Join with your email and tell us who you brief; it takes about a minute.") + f'''
<section class="sec"><div class="wrap ea">
  <div class="why">
    <h2>What do I get with early access?</h2>
    <ul>
      <li>{ic(I["mail"])}<div><b>An invitation to try it first</b>When the brief maker is ready to test, early-access members hear first.</div></li>
      <li>{ic(I["chat"])}<div><b>A say in what comes first</b>Your answers decide which templates and features we build next.</div></li>
      <li>{ic(I["eye"])}<div><b>Honest progress notes</b>Occasional emails about what's built. Unsubscribe anytime.</div></li>
    </ul>
    <p class="small" style="margin-top:22px">Free. No payment details. See the <a href="{R}privacy/">privacy draft</a> for how answers are used.</p>
  </div>
  <div class="fcardx">
    {preview_box}
    <div class="summary" id="ea-summary" role="alert" tabindex="-1"></div>
    <form id="ea-form" novalidate>
      <div class="field"><label for="f-email">Email <span class="opt">(required)</span></label>
        <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required aria-required="true" aria-describedby="err-email">
        <p class="err" id="err-email">{ALERT}<span></span></p></div>
      <div class="field"><label for="f-first_name">First name <span class="opt">(optional)</span></label>
        <input id="f-first_name" name="first_name" type="text" autocomplete="given-name" maxlength="60" aria-describedby="err-first_name">
        <p class="err" id="err-first_name">{ALERT}<span></span></p></div>
      <div class="field"><label for="f-audience">Who do you brief? <span class="opt">(optional)</span></label>
        <select id="f-audience" name="audience">{audh}</select></div>
      <div class="field"><fieldset class="radios"><legend>Which plan would you most likely pick? <span class="opt">(optional)</span></legend>{planh}</fieldset>
        <p class="small" style="margin:8px 0 0">Planned prices; nothing is charged. <a href="{R}pricing/">Compare plans</a></p></div>
      <div class="field"><label for="f-first_brief">What's the first brief you'd make? <span class="opt">(optional)</span></label>
        <p class="hint" id="hint-first_brief">A few words is plenty.</p>
        <input id="f-first_brief" name="first_brief" type="text" maxlength="200" placeholder="e.g. Weekly update for my boss" aria-describedby="hint-first_brief err-first_brief">
        <p class="err" id="err-first_brief">{ALERT}<span></span></p></div>
      <div class="hp" aria-hidden="true"><label for="f-website">Leave this empty</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
      <div class="field"><label class="check" for="f-consent"><input id="f-consent" name="consent" type="checkbox" required aria-required="true" aria-describedby="err-consent"><span>Email me about early access and the launch. I can unsubscribe anytime. (<a href="{R}privacy/">Privacy draft</a>)</span></label>
        <p class="err" id="err-consent">{ALERT}<span></span></p></div>
      <div class="form-actions"><button class="btn btn-primary" type="submit">Get early access</button><span class="small">Takes about a minute.</span></div>
    </form>
    <div class="result preview" id="ea-preview" role="status" tabindex="-1">
      <h3>Early access opens soon — form not connected yet</h3>
      <p>Thanks for trying it. This is a preview, so <b>nothing was sent or saved</b>. Your answers are still in the form above.</p>
      <ul><li>When the list opens, this same button will add you to it.</li><li>Want to see what happens after a real sign-up? <a href="thanks/">Preview the thank-you page</a>.</li></ul>
    </div>
    <div class="result fail" id="ea-fail" role="alert" tabindex="-1"><b>That didn't go through.</b> Your answers are still here. Check your connection and press the button again in a minute.</div>
  </div>
</div></section>'''
    cfg = json.dumps(FORM_CONFIG)
    return page("early-access/", "Get early access · Make Better Briefs",
                "Join the Make Better Briefs early-access list: try the brief maker first and tell us which templates to build. Free; nothing is for sale yet.",
                body, scripts=f'<script>window.MBB_FORM_CONFIG={cfg};</script>\n<script src="{R}early-access.js?v={V}" defer></script>', crumbs=[("Early access", "early-access/")])

def thanks():
    R = "../../"
    body = f'''<section class="phero"><div class="stars"></div><div class="wrap center">
  <div class="bigmark">{svg(CHECK[CHECK.find(">")+1:CHECK.rfind("</svg>")], 34)}</div>
  <h1>You're on the list.</h1>
  <p class="sub" style="margin:0 auto">Thanks for joining Make Better Briefs early access. Check your inbox: you may get a short email asking you to confirm.</p>
  <div class="cta"><a class="btn btn-primary" href="{R}samples/">See sample briefs</a><a class="btn btn-ghost" href="{R}templates/">Browse templates</a></div>
</div></section>
<section class="sec"><div class="wrap center"><h2>What happens next</h2><p class="lead" style="margin:0 auto">We'll email you when there's something to try. Until then, the samples show the kind of one-page brief it makes.</p></div></section>'''
    return page("early-access/thanks/", "You're on the list · Make Better Briefs", "Thanks for joining the Make Better Briefs early-access list.", body)

DRAFT = '<div class="draft">' + INFO + f'<div><b>Draft — pending review.</b> A plain-language draft, not legal advice. It may change before launch. Last updated {BUILD_DATE}.</div></div>'

HOSTING_NOTE = ("""This preview is hosted on GitHub Pages, which logs visitors' IP addresses for security (<a href="https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages#data-collection" rel="noopener">GitHub's note</a>).""" if PREVIEW else
                "The site is hosted on Cloudflare Pages. Like any web host, Cloudflare processes visitors' IP addresses to deliver the pages and protect the site.")
def privacy():
    R = "../"
    body = phero(R, "Privacy", "Privacy (draft)", "Privacy, <em>in plain words.</em>", "The early-access list collects your email and, if you choose, a few answers about how you'd use Make Better Briefs. Nothing is sold, and the site sets no cookies.") + f'''
<section class="sec"><div class="wrap prose">
  {DRAFT}
  <h2>Who we are</h2><p>Make Better Briefs is a One to Better project. Contact details will be added here before the early-access list opens.</p>
  <h2>What we collect</h2><p>Only what you type into the early-access form: your email address (required) and, if you choose, your first name, who you brief, the plan you'd most likely pick, and the first brief you'd make. We also record that you ticked the consent box.</p>
  <h2>What we don't collect</h2><ul><li>No accounts or passwords. Nothing can be bought, so no payment details.</li><li>No advertising trackers, and this site sets no cookies.</li><li>Fonts are served from this site, not a third party.</li></ul>
  <h2>Visit statistics</h2><p>{"We use" if FATHOM_SITE_ID else "We plan to use"} <a href="https://usefathom.com/docs/troubleshooting/cookies" rel="noopener">Fathom Analytics</a>, a cookie-free analytics service, to count page visits and a few clicks, such as pressing Get early access, sending the form or opening a sample PDF. Fathom doesn't use cookies. It processes your IP (internet protocol) address and browser type on our behalf to count visits, using site-specific signatures that change daily, and it doesn't tell us who you are. {"" if FATHOM_SITE_ID else "It isn't switched on yet."}</p>
  <h2>Why we use it</h2><ul><li>To email you about early access and the launch.</li><li>To understand who would use Make Better Briefs and which templates and features to build first.</li></ul>
  <h2>Where it's kept</h2><p>Once the form is connected, your answers will be stored with the email service that sends our emails (we expect to use beehiiv). We'll name the service here before the form goes live. {HOSTING_NOTE}</p>
  <h2>Sharing</h2><p>We don't sell or rent your information. It's shared only with the services that run the list and send the emails.</p>
  <h2>How long we keep it</h2><p>Until you unsubscribe or ask us to delete it. If the project doesn't go ahead, we'll delete the list.</p>
  <h2>Your choices</h2><ul><li>Every email will have an unsubscribe link.</li><li>You can ask for a copy of what we hold, a correction, or deletion.</li></ul>
  <h2>Children</h2><p>Early access is not meant for children under 13, and we don't knowingly collect their information.</p>
  <h2>Changes</h2><p>If this policy changes, we'll update the date at the top. If a change affects how we use what you've already given us, we'll email you first.</p>
</div></section>'''
    return page("privacy/", "Privacy (draft) · Make Better Briefs", "Plain-language privacy draft for the Make Better Briefs early-access list: what is collected, why, where it is kept and your choices.", body, crumbs=[("Privacy", "privacy/")])

def terms():
    R = "../"
    body = phero(R, "Terms", "Terms (draft)", "Terms of use, <em>in plain words.</em>", "This is a preview site: nothing can be bought, the samples are examples to check against their sources, and early access is free with no obligation.") + f'''
<section class="sec"><div class="wrap prose">
  {DRAFT}
  <h2>This is a preview</h2><p>Make Better Briefs is in early access. The brief maker isn't open, and nothing can be bought on this site.</p>
  <h2>Planned pricing</h2><p>Prices on the pricing page are planned for launch. They may change, and they aren't an offer to sell.</p>
  <h2>Sample briefs</h2><p>The samples are examples of the format. Each was checked against its sources on the date shown, and facts can change after that date. Check the linked sources before relying on a sample, and don't treat any sample as legal, medical, financial or other professional advice. Some samples use invented teams and numbers, labeled on the page.</p>
  <h2>Early access</h2><p>Joining is free and doesn't commit you to anything. We may change or end early access at any time.</p>
  <h2>Your content</h2><p>When the brief maker opens, what you put into it will stay yours. We'll set out how it's handled before launch.</p>
  <h2>Our content</h2><p>The site design, templates and sample briefs belong to One to Better. You're welcome to share the sample PDFs unchanged.</p>
  <h2>No warranty</h2><p>The site and samples are provided as they are, without promises that they're complete, current or error-free.</p>
  <h2>Changes</h2><p>We may update these terms; the date at the top shows the latest version.</p>
</div></section>'''
    return page("terms/", "Terms (draft) · Make Better Briefs", "Plain-language terms draft for the Make Better Briefs preview site and early-access list: preview status, planned pricing and sample briefs.", body, crumbs=[("Terms", "terms/")])

def notfound():
    R = ROOT_PATH; A = ROOT_PATH + ASSET_REL
    body = f'''<section class="phero"><div class="stars"></div><div class="wrap center">
  <p class="eyebrow">Error 404</p>
  <h1>That page isn't here.</h1>
  <p class="sub" style="margin:0 auto">The link may be old or mistyped. These will get you back on track.</p>
  <div class="cta"><a class="btn btn-primary" href="{R}">Go to the home page</a><a class="btn btn-ghost" href="{R}samples/">See sample briefs</a></div>
</div></section>
<section class="sec"><div class="wrap center"><p class="lead" style="margin:0 auto">Looking for something specific? Try <a href="{R}templates/">Templates</a>, <a href="{R}pricing/">Planned pricing</a>, <a href="{R}faq/">FAQ</a> or <a href="{R}early-access/">Early access</a>.</p></div></section>'''
    return page("404.html", "Page not found · Make Better Briefs", "This page doesn't exist. Find templates, sample briefs and early access on Make Better Briefs.", body, R=R, A=A)

# ============================================================================================================
PAGES = [("index.html", home), ("templates/index.html", templates), ("samples/index.html", samples), ("how-it-works/index.html", how),
         ("pricing/index.html", pricing), ("faq/index.html", faq), ("about/index.html", about), ("early-access/index.html", early_access),
         ("early-access/thanks/index.html", thanks), ("privacy/index.html", privacy), ("terms/index.html", terms), ("404.html", notfound)]

def llms_txt():
    _cat = json.load(open(os.path.join(HERE, "data", "template-catalog.json")))
    _nt = sum(len(f["t"]) for f in _cat["fields"]); _nf = len(_cat["fields"])
    pages = [("", "Home", "What Make Better Briefs is, what a one-page brief is, how it differs from a general chat assistant, status and planned pricing."),
             ("templates/", "Templates", f"The five template families (Executive, Team, Small Business, Family, Classroom) and {_nt} template ideas across {_nf} fields, including the new Creative Bio."),
             ("samples/", "Sample briefs", "Seven finished sample one-page briefs with sources, as images and PDFs."),
             ("how-it-works/", "How it works", "The five-step process (topic, sourced facts, template by reader, one-page brief, export) and what is built versus coming."),
             ("pricing/", "Planned pricing", "Planned launch plans: Free $0, Pro $8/month or $72/year, Team $24/month for up to 5. Nothing is for sale yet."),
             ("faq/", "FAQ", "Early access, where facts come from, editing, plans, AI training and data use."),
             ("about/", "About", "Who makes it (One to Better) and why."),
             ("early-access/", "Early access", "Join the free early-access list."),
             ("privacy/", "Privacy (draft)", "Plain-language privacy draft, pending review."),
             ("terms/", "Terms (draft)", "Plain-language terms draft, pending review.")]
    lines = "\n".join(f"- [{t}]({SITE}{u}): {d}" for u, t, d in pages)
    samples = "\n".join(f"- [{H.unescape(x[3])} ({x[1].split(' ·')[0]} template, PDF)]({SITE}assets/pdf/mbb-sample-{x[0]}.pdf)" for x in SAMPLES)
    return f"""# Make Better Briefs

> Make Better Briefs is a web tool, in early access, that turns a topic, a link or notes into a one-page brief: the bottom line up front (BLUF), visuals instead of paragraphs, and a source on every fact. It is a One to Better project. As of {BUILD_DATE} the brief maker is not open and nothing is for sale; the templates and sample briefs are ready.

Key facts:
- One-page brief: a single page that explains one topic for one reader, main point first, each supporting fact with its source.
- BLUF means bottom line up front: putting the main point at the start. U.S. Army Regulation 25-50, para. 1-38b, names it one of two essential requirements of Army writing ({AR2550}).
- Five template families: Executive (planned Free), Team, Small Business, Family, Classroom (planned Pro and Team).
- Planned launch pricing (not on sale): Free $0 (3 briefs a month, Executive template, PDF, small footer); Pro $8 a month or $72 a year; Team $24 a month for up to 5 people.
- Unverified claims are marked or left out. Every brief is one letter-size page.

## Pages
{lines}

## Sample briefs
{samples}
"""

def main():
    for path, fn in PAGES:
        out = os.path.join(OUT_DIR, path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        html = fn()
        open(out, "w").write(html)
        print("ok", path, len(html))
    urls = [p for p, _ in PAGES if p not in ("404.html", "early-access/thanks/index.html")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{BASE}{p.replace("index.html", "")}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n' for p in urls) + "</urlset>\n"
    open(os.path.join(OUT_DIR, "sitemap.xml"), "w").write(sm)
    # robots.txt is production-ready (it only takes effect at the domain root). The preview is kept out of search by the
    # noindex meta tag on every /next/ page, because a robots.txt inside /next/ is never read by crawlers.
    robots = f"""# Make Better Briefs · robots.txt (production-ready, {BUILD_DATE})
# Search and AI-search crawlers are welcome. Training-only crawlers (GPTBot, ClaudeBot, CCBot, Google-Extended,
# Applebot-Extended) are allowed by default; block them here if One to Better decides to opt out of model training.
User-agent: *
Allow: /
Disallow: /mocks/
Disallow: /early-access/thanks/

Sitemap: {SITE}sitemap.xml
"""
    open(os.path.join(OUT_DIR, "robots.txt"), "w").write(robots)
    open(os.path.join(OUT_DIR, "llms.txt"), "w").write(llms_txt())
    print("ok sitemap.xml robots.txt llms.txt")

if __name__ == "__main__":
    main()
