/* Make Better Briefs /next/ shared script: mobile menu, sample lightbox, hero source chips. */
// Fathom events. window.mbbTrack is a no-op until FATHOM_SITE_ID is set in build.py (then the Fathom script loads).
window.mbbTrack = function (name) { try { if (window.fathom && typeof window.fathom.trackEvent === 'function') window.fathom.trackEvent(name); } catch (e) {} };
(function () {
  var page = document.body.dataset.page || 'page';
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href');
    if (/early-access\/(\?|$)/.test(href)) {
      mbbTrack('Get early access click: ' + page);
      var m = href.match(/[?&]plan=([a-z-]+)/);
      if (m && page === 'pricing') mbbTrack('Pricing plan click: ' + m[1]);
    } else if (/\.pdf$/i.test(href)) {
      mbbTrack('Sample PDF open');
    }
  });
})();
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile menu
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('mnav');
  if (btn && nav) {
    var setOpen = function (open) {
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      nav.hidden = !open;
      btn.querySelector('.i-open').style.display = open ? 'none' : '';
      btn.querySelector('.i-close').style.display = open ? '' : 'none';
    };
    btn.addEventListener('click', function () { setOpen(btn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { setOpen(false); btn.focus(); }
    });
    addEventListener('resize', function () { if (innerWidth > 900) setOpen(false); });
  }

  // Lightbox for sample previews (native <dialog>: focus trap + Esc built in)
  var dlg = document.getElementById('lightbox');
  if (dlg && dlg.showModal) {
    var img = dlg.querySelector('img'), cap = dlg.querySelector('.lbcap span'), pdf = dlg.querySelector('.lbcap a'), opener = null;
    document.querySelectorAll('[data-full]').forEach(function (b) {
      b.addEventListener('click', function () {
        opener = b;
        img.src = b.dataset.full;
        img.alt = (b.dataset.title || 'Sample brief') + ', full size';
        cap.textContent = b.dataset.title || '';
        if (b.dataset.pdf) { pdf.href = b.dataset.pdf; pdf.hidden = false; } else { pdf.hidden = true; }
        dlg.showModal();
        dlg.querySelector('.close').focus();
      });
    });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.closest('.close')) dlg.close(); });
    dlg.addEventListener('close', function () { if (opener) opener.focus(); });
  }

  // Home hero: source chips rising off the beam
  var sc = document.getElementById('srcchips');
  if (sc && !reduce) {
    var src = ['eur-lex.europa.eu', 'tsa.gov', 'noaa.gov', 'ready.gov', 'blog.google', 'dhs.gov', 'cdc.gov', 'consilium.europa.eu'], n = 0;
    setInterval(function () {
      if (document.hidden || sc.dataset.paused) return;
      var c = document.createElement('div');
      c.className = 'srcchip';
      c.innerHTML = '<i>✓</i>' + src[n++ % src.length];
      sc.appendChild(c);
      setTimeout(function () { c.remove(); }, 5000);
    }, 1600);
  }

  // Pause control for the hero drift (motion longer than 5 s gets a pause button)
  var pb = document.getElementById('driftpause');
  if (pb) {
    var drift = document.querySelector('.drift');
    if (reduce) { pb.hidden = true; }
    pb.addEventListener('click', function () {
      var paused = drift.classList.toggle('paused');
      pb.setAttribute('aria-pressed', String(paused));
      pb.textContent = paused ? 'Play motion' : 'Pause motion';
      if (sc) { if (paused) sc.dataset.paused = '1'; else delete sc.dataset.paused; }
    });
  }
})();

// Tabs (home: first-version screens). Arrow keys, Home/End; #step-N deep link.
(function () {
  var tabs = [].slice.call(document.querySelectorAll('[role=tab]'));
  if (!tabs.length) return;
  function sel(t, focus) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) t.focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { sel(t); });
    t.addEventListener('keydown', function (e) {
      var k = e.key, j = k === 'ArrowRight' ? i + 1 : k === 'ArrowLeft' ? i - 1 : k === 'Home' ? 0 : k === 'End' ? tabs.length - 1 : null;
      if (j === null) return;
      e.preventDefault(); sel(tabs[(j + tabs.length) % tabs.length], true);
    });
  });
  var m = location.hash.match(/^#step-(\d)$/); if (m && tabs[m[1] - 1]) sel(tabs[m[1] - 1]);
})();
// Compact roadmap on phones: only Ready now starts open (tap to open).
(function () {
  // On wider screens the roadmap columns stay open: the summary is a heading, not a toggle.
  document.querySelectorAll('.status.four summary').forEach(function (sm) {
    sm.addEventListener('click', function (e) { if (innerWidth >= 600) e.preventDefault(); });
  });
  if (innerWidth >= 600) return;
  document.querySelectorAll('.status.four details:not(.ready)').forEach(function (d) { d.open = false; });
})();

// Compare table on phones: first 6 rows, then "Show 4 more rows".
(function () {
  var btn = document.querySelector('.cmpmore'), rows = document.querySelectorAll('.cmp tr.cmx');
  if (!btn || !rows.length || innerWidth > 640) return;
  var set = function (open) { rows.forEach(function (r) { r.hidden = !open; }); btn.setAttribute('aria-expanded', String(open)); btn.textContent = open ? 'Show fewer rows' : 'Show ' + rows.length + ' more rows'; };
  btn.hidden = false; set(false);
  btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
})();
// Theme: Light / Dark / System. The inline <head> script already applied it before first paint; this keeps the
// switch, storage, other tabs and the device setting in step.
(function () {
  var d = document.documentElement, mq = matchMedia('(prefers-color-scheme: light)');
  var COLOR = { light: '#f7f4f0', dark: '#141831' };
  function pref() { var s; try { s = localStorage.getItem('mbb-theme'); } catch (e) {} return s === 'light' || s === 'dark' ? s : 'system'; }
  function apply(p) {
    var t = p === 'system' ? (mq.matches ? 'light' : 'dark') : p;
    d.setAttribute('data-theme', t); d.setAttribute('data-theme-pref', p);
    document.querySelectorAll('meta[name=theme-color]').forEach(function (m) {
      if (!m.dataset.media) m.dataset.media = m.getAttribute('media') || '';
      if (p === 'system') { m.content = /light/.test(m.dataset.media) ? COLOR.light : COLOR.dark; if (m.dataset.media) m.setAttribute('media', m.dataset.media); }
      else { m.content = COLOR[t]; m.removeAttribute('media'); }
    });
    document.querySelectorAll('[data-theme-set]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.themeSet === p)); });
  }
  document.querySelectorAll('[data-theme-set]').forEach(function (b) {
    b.addEventListener('click', function () {
      var p = b.dataset.themeSet;
      try { if (p === 'system') localStorage.removeItem('mbb-theme'); else localStorage.setItem('mbb-theme', p); } catch (e) {}
      apply(p);
    });
  });
  var onChange = function () { if (pref() === 'system') apply('system'); };
  if (mq.addEventListener) mq.addEventListener('change', onChange); else if (mq.addListener) mq.addListener(onChange);
  addEventListener('storage', function (e) { if (e.key === 'mbb-theme') apply(pref()); });
  apply(pref());
})();
