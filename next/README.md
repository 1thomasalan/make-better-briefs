# Make Better Briefs · /next/ preview (2026-11-29)

Multi-page early-access site, built for review before it replaces the root page. Preview: https://1thomasalan.github.io/make-better-briefs/next/ (every page is `noindex, nofollow` while `PREVIEW = True`).

## Build
`python3 next/build.py github` (preview) or `python3 next/build.py cloudflare` (production) writes every page, `sitemap.xml`, `robots.txt` and `llms.txt`. One header, footer and set of SEO tags come from `page()` in build.py, so pages stay consistent. Edit build.py, never the generated HTML.

Pages: `/` home · `/templates/` · `/samples/` · `/how-it-works/` · `/pricing/` · `/faq/` · `/about/` · `/early-access/` (+ `/early-access/thanks/`) · `/privacy/` · `/terms/` · `404.html`.
Shared files: `styles.css`, `site.js` (menu, lightbox, hero motion pause), `templates.js`, `early-access.js`, `fonts/` (Geist + Geist Mono, SIL Open Font License, self-hosted), `og-image.jpg` (1200×630), `favicon.svg`, `apple-touch-icon.png`, `data/template-catalog.json` (copy of the project catalog; "Strategy brief" and "Role brief" renamed).
Sample images and PDFs are copied into `next/assets/`, so the folder is self-contained. Deployment, Cloudflare Pages, domain redirects, Search Console and Fathom: see `DEPLOY.md`.

## Early-access form wiring (beehiiv later)
Change only `FORM_CONFIG` at the top of build.py, then rebuild:
- `"provider": "none"` (now): the form validates, then shows "Early access opens soon — form not connected yet". Nothing is sent or stored.
- `"provider": "relay"` + `FORM_ENDPOINT`: the form POSTs JSON `{email, first_name, audience, plan, first_brief, consent, source, page}` to a small server-side relay (for example a Cloudflare Worker) that holds the beehiiv API key and calls `POST https://api.beehiiv.com/v2/publications/{publicationId}/subscriptions` with `custom_fields`. The thank-you page shows only after a 2xx answer. Keeps this form's design and all five questions.
- `"provider": "beehiiv-embed"` + `EMBED_SRC`: swaps this form for beehiiv's own embed script (Subscribers > Subscribe forms > Get embed code, Regular layout). beehiiv's form builder supports custom fields (text, list single/multi-select, true/false), so the questions can be recreated there.
Never put the beehiiv API key in this repo or in browser code.

## Production
See `DEPLOY.md`: Cloudflare Pages builds `next/` with `python3 next/build.py cloudflare` and serves it at https://makebetterbriefs.com/.
