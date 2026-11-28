/* Early access form.
   Wiring lives in ONE place: window.MBB_FORM_CONFIG (set in build.py → FORM_CONFIG, printed into the page).
     provider: "none"           → not connected: validates, then shows the "not connected yet" preview panel. Nothing is sent.
               "relay"          → POSTs JSON to FORM_ENDPOINT (a small server-side relay, e.g. a Cloudflare Worker that holds the
                                  beehiiv API key and calls POST /v2/publications/{id}/subscriptions with custom_fields).
               "beehiiv-embed"  → replaces this form with beehiiv's own embed script (EMBED_SRC). Custom fields are set up in beehiiv.
   The form never pretends to succeed: the thank-you page is shown only after the relay answers 2xx. */
(function () {
  var C = window.MBB_FORM_CONFIG || { provider: 'none' };
  var form = document.getElementById('ea-form');
  if (!form) return;
  var btn = form.querySelector('[type=submit]');
  var summary = document.getElementById('ea-summary');
  var preview = document.getElementById('ea-preview');
  var fail = document.getElementById('ea-fail');

  // Prefill from the link that brought them (?plan=pro, ?ref=template-request)
  var q = new URLSearchParams(location.search);
  var plan = q.get('plan');
  if (plan) { var r = form.querySelector('input[name=plan][value="' + plan + '"]'); if (r) r.checked = true; }
  if (q.get('ref') === 'template-request') { var fb = form.elements.first_brief; fb.placeholder = 'The template you wish existed, e.g. a monthly church budget update'; }

  // beehiiv embed mode: swap our form for beehiiv's script
  if (C.provider === 'beehiiv-embed' && C.EMBED_SRC) {
    var holder = document.createElement('div');
    var s = document.createElement('script'); s.async = true; s.src = C.EMBED_SRC;
    holder.appendChild(s);
    form.replaceWith(holder);
    var n = document.getElementById('ea-notice'); if (n) n.remove();
    return;
  }

  var rules = {
    email: function (v) { return !v ? 'Enter your email address.' : (/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? '' : 'Enter an email address like name@example.com.'); },
    consent: function (v, el) { return el.checked ? '' : 'Tick the box so we can email you about early access.'; },
    first_brief: function (v) { return v.length > 200 ? 'Keep it under 200 characters.' : ''; },
    first_name: function (v) { return v.length > 60 ? 'Keep it under 60 characters.' : ''; }
  };
  function setErr(name, msg) {
    var el = form.elements[name], e = document.getElementById('err-' + name);
    if (!el || !e) return;
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    e.querySelector('span').textContent = msg;
    e.classList.toggle('on', !!msg);
  }
  function validate() {
    var bad = [];
    Object.keys(rules).forEach(function (name) {
      var el = form.elements[name]; var v = (el.value || '').trim();
      var msg = rules[name](v, el); setErr(name, msg); if (msg) bad.push({ name: name, msg: msg });
    });
    return bad;
  }
  // Re-check a field once it has been flagged
  form.addEventListener('input', function (e) { var n = e.target.name; if (rules[n] && e.target.getAttribute('aria-invalid') === 'true') setErr(n, rules[n]((e.target.value || '').trim(), e.target)); });
  form.addEventListener('change', function (e) { var n = e.target.name; if (n === 'consent' && e.target.getAttribute('aria-invalid') === 'true') setErr(n, rules[n]('', e.target)); });

  function data() {
    var p = form.querySelector('input[name=plan]:checked');
    return {
      email: form.elements.email.value.trim(),
      first_name: form.elements.first_name.value.trim(),
      audience: form.elements.audience.value,
      plan: p ? p.value : '',
      first_brief: form.elements.first_brief.value.trim(),
      consent: form.elements.consent.checked,
      source: 'makebetterbriefs-early-access',
      page: location.href
    };
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    preview.classList.remove('on'); fail.classList.remove('on');
    if (form.elements.website.value) return; // honeypot: bots fill it, people never see it
    var bad = validate();
    if (bad.length) {
      summary.innerHTML = '<b>Please fix ' + (bad.length === 1 ? 'one thing' : bad.length + ' things') + ':</b> ' +
        bad.map(function (b) { return '<a href="#f-' + b.name + '">' + b.msg + '</a>'; }).join(' ');
      summary.classList.add('on');
      form.elements[bad[0].name].focus();
      return;
    }
    summary.classList.remove('on');
    if (window.mbbTrack) mbbTrack('Early access form submit');

    if (C.provider !== 'relay' || !C.FORM_ENDPOINT) {
      // Not connected yet: say so plainly. Nothing is sent or stored; answers stay in the form.
      preview.classList.add('on');
      preview.focus();
      return;
    }
    btn.setAttribute('aria-busy', 'true'); btn.disabled = true; btn.textContent = 'Sending…';
    fetch(C.FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data()) })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); location.href = C.THANKS_URL || 'thanks/'; })
      .catch(function () {
        fail.classList.add('on'); fail.focus();
        btn.removeAttribute('aria-busy'); btn.disabled = false; btn.textContent = 'Get early access';
      });
  });
})();
