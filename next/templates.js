/* Templates page: hero deck + finder, family highlight, Browse by field filter (cards are rendered in the HTML). */
(function () {
  var A = document.body.dataset.assets;           // path to /assets/
  var S = document.body.dataset.samples;          // path to samples page
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var F = JSON.parse(document.getElementById('families').textContent);
  var names = {}, idx = {};
  F.forEach(function (x, i) { names[x.k] = x.n; idx[x.k] = i; });

  // ---------- hero deck ----------
  var deck = document.getElementById('deck'), tagc = document.getElementById('tagc'), dots = document.getElementById('dots');
  var CP = [[2, 16], [76, 8], [0, 66], [78, 60]];
  F.forEach(function (x, i) {
    var d = document.createElement('button');
    d.type = 'button'; d.className = 'sh'; d.dataset.i = i;
    d.setAttribute('aria-label', 'Show the ' + x.n + ' template');
    d.innerHTML = '<img src="' + A + 'samples/' + x.k + '-thumb.webp" alt="" width="560" height="724">';
    d.addEventListener('click', function () { stop(); show(i); });
    deck.appendChild(d);
    dots.insertAdjacentHTML('beforeend', '<i></i>');
  });
  var cur = 0, timer = null;
  function narrow() { return matchMedia('(max-width:980px)').matches; }
  function show(a) {
    cur = a; var sp = narrow() ? 54 : 84;
    deck.querySelectorAll('.sh').forEach(function (el) {
      var d = (+el.dataset.i - a + 5) % 5; if (d > 2) d -= 5; var ad = Math.abs(d);
      el.style.transform = 'translate(' + d * sp + 'px,' + (ad * 16 - 14) + 'px) rotate(' + d * 7 + 'deg) scale(' + (1 - ad * .09) + ')';
      el.style.zIndex = 20 - ad;
      el.style.filter = ad ? 'brightness(' + (1 - ad * .14) + ') saturate(.9)' : 'none';
      el.classList.toggle('act', !ad);
      el.setAttribute('aria-current', ad ? 'false' : 'true');
    });
    dots.querySelectorAll('i').forEach(function (e, i) { e.classList.toggle('on', i === a); });
    var x = F[a];
    tagc.innerHTML = '<span class="badge ' + x.b + '">' + (x.b === 'free' ? 'FREE' : 'PRO') + '</span><b>' + x.n + '</b><span class="for">' + x.f.replace(/^For /, 'for ') + '</span>';
    deck.querySelectorAll('.chipf').forEach(function (c) { c.remove(); });
    x.c.slice(0, 4).forEach(function (t, j) {
      var c = document.createElement('span'); c.className = 'chipf'; c.setAttribute('aria-hidden', 'true'); c.textContent = t;
      c.style.left = CP[j][0] + '%'; c.style.top = CP[j][1] + '%'; deck.appendChild(c);
      setTimeout(function () { c.classList.add('show'); }, reduce ? 0 : 180 + j * 140);
    });
  }
  var pause = document.getElementById('deckpause');
  function stop() { clearInterval(timer); timer = null; if (pause) { pause.textContent = 'Play'; pause.setAttribute('aria-pressed', 'true'); } }
  function play() { if (reduce) return; clearInterval(timer); timer = setInterval(function () { if (!document.hidden) show((cur + 1) % 5); }, 3400); if (pause) { pause.textContent = 'Pause'; pause.setAttribute('aria-pressed', 'false'); } }
  show(0);
  if (reduce) { if (pause) pause.hidden = true; } else { play(); }
  if (pause) pause.addEventListener('click', function () { timer ? stop() : play(); });
  deck.addEventListener('mouseenter', function () { if (timer) stop(); });
  var rz; addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { show(cur); }, 120); });

  // ---------- finder ----------
  var pills = document.querySelectorAll('#finder .pill');
  pills.forEach(function (p) {
    p.addEventListener('click', function () {
      var k = p.dataset.r;
      pills.forEach(function (q) { q.setAttribute('aria-pressed', String(q.dataset.r === k && q === p)); });
      stop(); show(idx[k]);
      document.querySelectorAll('.fcard').forEach(function (c) { c.classList.toggle('hit', c.dataset.k === k); c.classList.toggle('dim', c.dataset.k !== k); });
      document.getElementById('match').innerHTML = 'Try the <b>' + names[k] + '</b> template. <a href="#families-list">See the five families</a>';
    });
  });

  // ---------- browse by field (cards are in the HTML; this only filters by field) ----------
  var fe = document.getElementById('fields'), live = document.getElementById('tlive');
  var secs = Array.prototype.slice.call(document.querySelectorAll('.tfield'));
  fe.innerHTML = secs.map(function (sec, i) {
    var h = sec.querySelector('.tfh'), n = h.firstChild.textContent.trim(), c = h.querySelector('small').textContent;
    return '<button type="button" class="fbtn" aria-pressed="' + (i ? 'false' : 'true') + '" data-i="' + i + '">' + n + '<small>' + c + '</small></button>';
  }).join('');
  fe.hidden = false; document.getElementById('tgrid').classList.add('filtering');
  function showField(i) {
    fe.querySelectorAll('.fbtn').forEach(function (b) { b.setAttribute('aria-pressed', String(+b.dataset.i === i)); });
    secs.forEach(function (sec, j) { sec.hidden = j !== i; });
    if (live) live.textContent = secs[i].querySelector('.tfh').textContent.replace(/\s+(\d+)$/, ': $1 templates');
  }
  fe.addEventListener('click', function (e) { var b = e.target.closest('.fbtn'); if (b) showField(+b.dataset.i); });
  showField(0);
})();
