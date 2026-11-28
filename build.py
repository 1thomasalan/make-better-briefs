# Builds index.html for the Make Better Briefs MVP site. Run: python3 build.py
CHECK='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
DASH='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 12h12"/></svg>'
def ic(p): return f'<div class="ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg></div>'
I={
 "long":'<path d="M4 6h16M4 10h16M4 14h10M4 18h7"/>',
 "trust":'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "ugly":'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 14h3"/>',
 "bluf":'<path d="M4 5h16"/><path d="M4 10h10M4 14h12M4 18h8"/>',
 "src":'<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
 "vis":'<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
 "tpl":'<path d="M12 3 3 8l9 5 9-5z"/><path d="m3 13 9 5 9-5"/>',
 "date":'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
 "page":'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>',
 "flag":'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
}
MARK='<svg width="18" height="22" viewBox="0 0 13 16"><rect x="0.75" y="0.75" width="11.5" height="14.5" rx="1.6" fill="none" stroke="#fff" stroke-width="1.3"/><rect x="3" y="3.2" width="7" height="1.7" rx="0.6" fill="#efb98f"/><rect x="3" y="7" width="7" height="0.9" rx="0.4" fill="#9aa0c4"/><rect x="3" y="9.4" width="5" height="0.9" rx="0.4" fill="#9aa0c4"/></svg>'
samples=[
 ("executive","Executive","free","EU AI Act: what the new timeline means","A board-memo brief on the EU AI Act after the July 2026 AI Omnibus: bottom line, key-date timeline, exposure meters, three options with a recommendation.","Sources: EU AI Act Service Desk, EUR-Lex (Reg. 2026/1744), Council of the EU, European Commission. Costs are illustrative.","lg"),
 ("family","Family","pro","Flying soon? Check your ID first","A plain-English fridge sheet: REAL ID at airport security, a yes/no flow, and the $45 TSA ConfirmID option for travelers without one.","Sources: TSA.gov (REAL ID, ConfirmID), DHS Thanksgiving travel release, 2026-11-24.","lg"),
 ("team","Team","pro","Web &amp; Digital Team Weekly","A weekly ops dashboard: KPI tiles, launch burn-up, kanban lanes, deadline strip and one ask of leadership.","Team names and numbers are sample data, clearly labeled. Holiday date: OPM.",""),
 ("small-business","Small Business","pro","Winter Weather Plan","A community notice for a small organization: the 2026–27 winter outlook, one cancel rule, volunteer sign-up roles and key dates.","Sources: NOAA winter outlook, National Weather Service, Ready.gov, CDC, CPSC. Organization name is a sample.",""),
 ("classroom","Classroom","pro","Real or AI? Check that image","A media-literacy worksheet for grades 7–12: goals, key words, a three-step Source / Search / Look check, and an exit ticket.","Sources: Google (SynthID Detector), News Literacy Project via TCEA, EU AI Act Service Desk.",""),
]
def sample(s):
    k,t,b,title,cap,src,sz=s
    return f'''<article class="sample {sz}">
  <button class="thumb" data-full="assets/samples/{k}.webp" aria-label="View the {t} sample full size">
    <span class="badge {b}">{"Free" if b=="free" else "Pro"}</span>
    <img src="assets/samples/{k}-thumb.webp" alt="{t} template sample one-page brief: {title}" loading="lazy" width="560" height="725">
  </button>
  <div class="body">
    <div class="tpl">{t} template</div>
    <h3>{title}</h3>
    <p>{cap}</p>
    <p class="src">{src}</p>
    <div class="act"><button class="btn btn-line btn-sm" data-full="assets/samples/{k}.webp">View full size</button><a class="btn btn-line btn-sm" href="assets/pdf/mbb-sample-{k}.pdf" target="_blank" rel="noopener">PDF</a></div>
  </div>
</article>'''
def li(x,ok=True): return f'<li class="{"" if ok else "no"}">{CHECK if ok else DASH}<span>{x}</span></li>'
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Make Better Briefs · One-page brief. Every fact sourced.</title>
<meta name="description" content="Turn a topic, a link or your notes into a clear, visual one-page brief with the bottom line up front and a source on every fact. By One to Better.">
<meta property="og:title" content="Make Better Briefs">
<meta property="og:description" content="One-page brief. Every fact sourced. Ready to share.">
<meta property="og:image" content="assets/hero-og.jpg">
<meta name="theme-color" content="#141831">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 13 16'%3E%3Crect x='.75' y='.75' width='11.5' height='14.5' rx='1.6' fill='%23141831'/%3E%3Crect x='3' y='3.2' width='7' height='1.7' rx='.6' fill='%23efb98f'/%3E%3Crect x='3' y='7' width='7' height='.9' fill='%239aa0c4'/%3E%3Crect x='3' y='9.4' width='5' height='.9' fill='%239aa0c4'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="styles.css?v=20261129c">
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="#top">{MARK} Make Better Briefs</a>
  <ul><li><a href="#how">How it works</a></li><li><a href="#samples">Sample briefs</a></li><li><a href="#features">Features</a></li><li><a href="#pricing">Pricing</a></li><li><a href="#faq">FAQ</a></li></ul>
  <button class="btn btn-primary btn-sm" data-mock>Start free</button>
</div></header>

<main id="top">
<section class="hero"><div class="stars"></div><div class="wrap">
  <div>
    <p class="eyebrow">Make Better Briefs · by One to Better</p>
    <h1>One-page brief. <em>Every fact sourced.</em> Ready to share.</h1>
    <p class="sub">Turn a topic, a link or your notes into a clear, visual one-page brief with the bottom line up front and a source on every fact. Export a PDF in minutes.</p>
    <div class="cta"><button class="btn btn-primary" data-mock>Make your first brief free</button><a class="btn btn-ghost" href="#samples">See sample briefs</a></div>
    <p class="fine">3 free briefs a month. No credit card.</p>
  </div>
  <div class="drift" aria-hidden="true">
    <div class="clip"><div class="stage"><div class="col"><div class="track"><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div></div></div><div class="col"><div class="track"><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div></div></div><div class="col"><div class="track"><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/team-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/small-business-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/family-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/executive-thumb.webp" alt="" width="560" height="724"></div><div class="sheet"><img src="assets/samples/classroom-thumb.webp" alt="" width="560" height="724"></div></div></div></div></div>
    <div class="beam"></div>
    <div class="srcchips" id="srcchips"></div>
  </div>
</div></section>

<section id="problem"><div class="wrap">
  <div class="head"><p class="eyebrow">The problem</p><h2>Most information is too long, too vague or too ugly to pass on.</h2></div>
  <div class="cards">
    <div class="card">{ic(I["long"])}<h3>Too long to read</h3><p>Reports, threads and videos bury the point.</p></div>
    <div class="card">{ic(I["trust"])}<h3>Hard to trust</h3><p>AI summaries skip the sources.</p></div>
    <div class="card">{ic(I["ugly"])}<h3>Ugly to share</h3><p>Copy-paste docs look like homework.</p></div>
  </div>
</div></section>

<section id="how" style="padding-top:0"><div class="wrap">
  <div class="head"><p class="eyebrow">How it works</p><h2>From messy input to a shareable page in four steps.</h2></div>
  <div class="steps">
    <div class="step"><div class="n">01</div><div class="tag">Input</div><h3>Drop in anything</h3><p>A topic, a link, a video or your notes.</p></div>
    <div class="step"><div class="n">02</div><div class="tag">Template</div><h3>Pick a template</h3><ul class="pills"><li class="free">Executive · Free</li><li>Team</li><li>Small Business</li><li>Family</li><li>Classroom</li></ul></div>
    <div class="step"><div class="n">03</div><div class="tag">Brief</div><h3>Get your one-page brief</h3><p>The bottom line first, visuals, and a source on every fact.</p></div>
    <div class="step"><div class="n">04</div><div class="tag">Share</div><h3>Export or share</h3><p>Download a PDF or PNG, or share a link.</p></div>
  </div>
</div></section>

<section id="samples" class="samples"><div class="wrap">
  <div class="head"><p class="eyebrow">Sample briefs</p><h2>Five templates, five audiences. Real topics, real sources.</h2><p>Every sample below is a finished one-page brief on a real, sourced topic. The Executive template is free; all five come with Pro and Team.</p></div>
  <div class="sgrid">
    {"".join(sample(s) for s in samples)}
  </div>
  <p class="note">Samples made 2026-11-25 and checked against their sources then. Illustrations were generated for each template; any sample names or numbers are labeled on the page.</p>
</div></section>

<section id="features"><div class="wrap">
  <div class="head"><p class="eyebrow">What makes it better</p><h2>Built for briefs people actually read and trust.</h2></div>
  <div class="cards">
    <div class="card">{ic(I["bluf"])}<h3>Bottom line up front</h3><p>Every time.</p></div>
    <div class="card">{ic(I["src"])}<h3>Source on every fact</h3><p>With a sources footer.</p></div>
    <div class="card">{ic(I["vis"])}<h3>Visual-first layouts</h3><p>Not walls of text.</p></div>
    <div class="card">{ic(I["tpl"])}<h3>Five templates</h3><p>For five audiences.</p></div>
    <div class="card">{ic(I["date"])}<h3>Clear dates</h3><p>No “last Tuesday”.</p></div>
    <div class="card">{ic(I["page"])}<h3>One letter-size page</h3><p>Fits, guaranteed.</p></div>
    <div class="card">{ic(I["flag"])}<h3>Flags the unverified</h3><p>Anything it couldn’t check is marked.</p></div>
  </div>
</div></section>

<section id="who" style="padding-top:0"><div class="wrap">
  <div class="head"><p class="eyebrow">Who it’s for</p><h2>Anyone who has to explain something in a one-page brief.</h2></div>
  <div class="cards five">
    <div class="card"><h3>Managers</h3><p>Briefing their boss.</p></div>
    <div class="card"><h3>Teachers and students</h3><p>Lessons, reading and research, made clear.</p></div>
    <div class="card"><h3>Small business owners</h3><p>Decisions and updates in a one-page brief.</p></div>
    <div class="card"><h3>Families</h3><p>Sorting a big decision: benefits, a move, a medical plan.</p></div>
    <div class="card"><h3>Creators</h3><p>Turning research into shareable posts.</p></div>
  </div>
</div></section>

<section id="pricing" style="background:#efeaf2"><div class="wrap">
  <div class="head"><p class="eyebrow">Pricing</p><h2>Start free. Upgrade when briefs become a habit.</h2></div>
  <div class="plans">
    <div class="plan"><div class="tier">Free</div><div class="for">Try it out</div><div class="price">$0</div><div class="alt"></div>
      <ul>{li("3 briefs a month")}{li("1 template: Executive (BLUF)")}{li("PDF export")}{li("Small “Made with Make Better Briefs” footer")}{li("Brief history",False)}</ul>
      <button class="btn btn-dark" data-mock>Make your first brief free</button></div>
    <div class="plan pop"><div class="tier">Pro <span class="chip">Most popular</span></div><div class="for">For individuals</div><div class="price">$8 <small>a month</small></div><div class="alt">or $72 a year (save 25%)</div>
      <ul>{li("Unlimited briefs (fair use)")}{li("All 5 templates")}{li("PDF and PNG export")}{li("No footer, your own logo and colors")}{li("Brief history")}</ul>
      <button class="btn btn-primary" data-mock>Go Pro</button></div>
    <div class="plan"><div class="tier">Team</div><div class="for">Up to 5 people</div><div class="price">$24 <small>a month</small></div><div class="alt"></div>
      <ul>{li("Everything in Pro, for 5 people")}{li("All 5 templates")}{li("Shared brand kit")}{li("Shared library of briefs")}</ul>
      <button class="btn btn-dark" data-mock>Start a team</button></div>
  </div>
  <div class="compare"><table>
    <thead><tr><th></th><th>Free</th><th>Pro</th><th>Team</th></tr></thead>
    <tbody>
      <tr><th>Briefs</th><td>3 a month</td><td>Unlimited</td><td>Unlimited</td></tr>
      <tr><th>Templates</th><td>Executive only</td><td>All five</td><td>All five</td></tr>
      <tr><th>Export</th><td>PDF</td><td>PDF and PNG</td><td>PDF and PNG</td></tr>
      <tr><th>Branding</th><td class="muted">Small footer</td><td>Your logo and colors</td><td>Shared brand kit</td></tr>
      <tr><th>Library</th><td class="muted">—</td><td>Brief history</td><td>Shared library</td></tr>
    </tbody></table></div>
  <p class="note">Cancel anytime. Prices in US dollars.</p>
</div></section>

<section id="faq"><div class="wrap" style="max-width:780px">
  <div class="head"><p class="eyebrow">FAQ</p><h2>Questions, answered.</h2></div>
  <details open><summary>Where do the facts come from?</summary><p>Every fact links to its source in the footer. Anything that couldn’t be verified is marked as unverified, or left out.</p></details>
  <details><summary>Can I edit the brief?</summary><p>Yes, every word and section.</p></details>
  <details><summary>Which template is free?</summary><p>The Executive template, with the bottom line up front. Team, Small Business, Family and Classroom come with Pro and Team.</p></details>
  <details><summary>Is my content used to train AI?</summary><p>That’s our intent: no. We’ll confirm the AI provider’s terms and publish them before launch.</p></details>
  <details><summary>What if I go over 3 free briefs?</summary><p>Upgrade anytime, or wait for next month.</p></details>
</div></section>

<section class="closing"><div class="wrap">
  <h2>Your next one-page brief is three minutes away.</h2>
  <p>3 free briefs a month. No credit card.</p>
  <button class="btn btn-primary" data-mock>Make your first brief free</button>
</div></section>
</main>

<footer><div class="wrap">
  <span>Make Better Briefs · By One to Better · Preview build, 2026-11-27</span>
  <span>Sign-up and payments aren’t open yet.</span>
</div></footer>

<div class="overlay" id="lightbox" role="dialog" aria-modal="true" aria-label="Sample brief"><button class="close" aria-label="Close">×</button><div class="lb"><img alt=""></div></div>
<div class="overlay" id="mock" role="dialog" aria-modal="true" aria-label="Coming soon"><div class="dialog"><h3>Coming soon</h3><p>Make Better Briefs is in preview. Sign-up and payments aren’t open yet.</p><button class="btn btn-dark" data-close>Got it</button></div></div>
<script>
const lb=document.getElementById('lightbox'),mk=document.getElementById('mock');
document.querySelectorAll('[data-full]').forEach(b=>b.addEventListener('click',()=>{{const i=lb.querySelector('img');i.src=b.dataset.full;i.alt=(b.closest('.sample')?.querySelector('h3')?.textContent||'Sample')+' full size';lb.classList.add('open')}}));
document.querySelectorAll('[data-mock]').forEach(b=>b.addEventListener('click',()=>mk.classList.add('open')));
[lb,mk].forEach(o=>o.addEventListener('click',e=>{{if(e.target===o||e.target.matches('.close,[data-close]'))o.classList.remove('open')}}));
document.addEventListener('keydown',e=>{{if(e.key==='Escape')[lb,mk].forEach(o=>o.classList.remove('open'))}});
const sc=document.getElementById('srcchips');
if(sc&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{const src=["eur-lex.europa.eu","tsa.gov","noaa.gov","ready.gov","blog.google","dhs.gov","cdc.gov","consilium.europa.eu"];let n=0;
setInterval(()=>{{if(document.hidden)return;const c=document.createElement('div');c.className='srcchip';c.innerHTML='<i>✓</i>'+src[n++%src.length];sc.appendChild(c);setTimeout(()=>c.remove(),5000)}},1600)}}
</script>
</body>
</html>'''
open("index.html","w").write(html)
print("ok", len(html))
