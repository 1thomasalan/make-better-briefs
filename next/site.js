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
