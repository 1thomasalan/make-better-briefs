# Make Better Briefs · DEPLOY.md (2026-11-29)

Two targets, one set of files. `next/` is fully static and self-contained (pages, CSS, JS, fonts, sample images and PDFs in `next/assets/`), and every link and asset path is relative. Only `404.html` uses an absolute path, set by `BASE_PATH` in `build.py`.

| | Test (now) | Production (later) |
|---|---|---|
| Host | GitHub Pages | Cloudflare Pages |
| URL | https://1thomasalan.github.io/make-better-briefs/next/ | https://makebetterbriefs.com/ |
| Build | `python3 next/build.py github` | `python3 next/build.py cloudflare` |
| Indexing | every page `noindex, nofollow` | indexable (thank-you and 404 stay `noindex`) |
| OG image | served from github.io | served from makebetterbriefs.com |

Canonical URLs, `sitemap.xml`, JSON-LD and `llms.txt` always point at https://makebetterbriefs.com/ on both targets.

## 1. Test on GitHub Pages (current)
1. Edit `next/build.py` (never the generated HTML), run `python3 next/build.py github`.
2. Commit and push `main`. GitHub Pages serves the repo, so the preview is at `/make-better-briefs/next/`.
3. The root page (`/index.html`) and `/mocks/` are untouched by this build.

## 2. Production on Cloudflare Pages (after Alan approves)
1. Cloudflare dashboard → Workers & Pages → Create → Pages → Connect to Git → repo `1thomasalan/make-better-briefs`, branch `main`.
2. Build settings: Framework preset **None**; Build command `python3 next/build.py cloudflare`; Build output directory `next`. (Cloudflare's build image includes Python 3; if a build ever fails on that, run the command locally, commit a `dist/` copy and point the output directory there instead.)
3. Custom domains → add `makebetterbriefs.com` and `www.makebetterbriefs.com`. This needs makebetterbriefs.com's DNS on Cloudflare (change nameservers at Directnic to the two Cloudflare gives you) or a CNAME to `<project>.pages.dev`. **Not done yet; DNS is untouched.**
4. Redirect `www` → apex: Rules → Redirect Rules → "Redirect from WWW to root" template, 301, preserve path and query.
5. `_headers` (security headers, long cache for fonts and assets, `X-Robots-Tag: noindex` on `*.pages.dev` previews and the thank-you page) and `_redirects` (`/join`, `/signup`, `/waitlist` → `/early-access/`; `/next/*` → `/*`) are already in `next/` and are read by Cloudflare Pages automatically. GitHub Pages ignores them.
6. `404.html` at the output root is served by Cloudflare Pages for any missing path.

## 3. Redirect the other domains to makebetterbriefs.com
`_redirects` cannot do domain-to-domain redirects (Cloudflare lists "Domain-level redirects" as unsupported). Pick one:
- **Cloudflare (recommended once the domains are on Cloudflare):** add thebetterbrief.com, getbetterbriefs.com and getthebluf.com as sites; give each a proxied placeholder DNS record (`A @ 192.0.2.1`, proxied, and `CNAME www @`, proxied); then Rules → Bulk Redirects → one list with three entries: source `thebetterbrief.com`, `getbetterbriefs.com`, `getthebluf.com` → target `https://makebetterbriefs.com`, status 301, tick *Preserve path suffix*, *Preserve query string*, *Include subdomains*.
- **Directnic URL forwarding (no nameserver change):** set each domain to forward (301, permanent) to `https://makebetterbriefs.com`. Check that HTTPS on the old domain works, or visitors typing `https://` will see a certificate warning.

## 4. Google Search Console
1. After the domain is live, add a **Domain property** for makebetterbriefs.com (verifies with a DNS TXT record; easiest once DNS is on Cloudflare), or a **URL-prefix property** with the HTML tag method.
2. For the HTML tag method: copy only the `content="…"` value into `GSC_VERIFICATION = ""` near the top of `next/build.py`, rebuild with `cloudflare`, push, then click Verify. The tag is emitted on every page only when the value is set.
3. Submit `https://makebetterbriefs.com/sitemap.xml`. Optional: add the site in Bing Webmaster Tools (it can import from Search Console).

## 5. Fathom Analytics (cookie-free)
1. Create the site in Fathom (Sites → Add site, domain `makebetterbriefs.com`) and copy its **Site ID**.
2. Paste it into `FATHOM_SITE_ID = ""` near the top of `next/build.py`, rebuild, push. With the value empty, no analytics script is emitted anywhere. When set, every page gets `<script src="https://cdn.usefathom.com/script.js" data-site="ID" defer></script>` and the privacy draft switches from "We plan to use" to "We use".
3. Events (sent by `site.js` and `early-access.js` through `fathom.trackEvent`, appear in Fathom after the first one fires):
   - `Get early access click: <page>` (every link to the early-access page; page = home, templates, samples, how-it-works, pricing, faq, about, privacy, terms, 404…)
   - `Early access form submit` (after the form passes validation; fires in the not-connected preview too, as a demand signal)
   - `Sample PDF open` (any sample PDF link, including the lightbox's "Open the PDF")
   - `Pricing plan click: free | pro | team` (plan buttons on the pricing page; a "Get early access click: pricing" fires too)
4. Fathom also counts test visits. To keep data clean, either leave `FATHOM_SITE_ID` empty on the GitHub preview build, or block `1thomasalan.github.io` and `*.pages.dev` in Fathom → Settings → your site → Firewall.

## 6. Early-access form (beehiiv)
See `README.md` → "Early-access form wiring". One config object, `FORM_CONFIG`, in `build.py`. Never put the beehiiv API key in this repo or in browser code.

## Go-live checklist
- [ ] Alan approves the preview
- [ ] beehiiv wired (`FORM_CONFIG`), test sign-up lands in beehiiv, thank-you page shows
- [ ] Contact address added to the privacy draft; privacy and terms reviewed
- [ ] AI-training FAQ answer approved
- [ ] Cloudflare Pages project + makebetterbriefs.com custom domain + www redirect
- [ ] Other three domains redirect (301) to makebetterbriefs.com
- [ ] `FATHOM_SITE_ID` and `GSC_VERIFICATION` set; sitemap submitted
- [ ] Check https://makebetterbriefs.com/robots.txt, /sitemap.xml, /llms.txt, a 404 URL, and an OG preview (e.g. LinkedIn Post Inspector)
