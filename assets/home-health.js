/* Homepage: Health Tips gallery (hover-expand, paged) and rotating phrases. Plain JS. */
(function () {
  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}

  /* ---- Rotating phrases: each one slides in, waits, slides out, then the next arrives ---- */
  [].slice.call(document.querySelectorAll('.rot[data-rot]')).forEach(function (el) {
    var list = el.getAttribute('data-rot').split('|');
    if (list.length < 2) return;
    el.setAttribute('aria-label', list.join('. '));
    var i = 0, span = document.createElement('span');
    span.setAttribute('aria-hidden', 'true'); span.textContent = list[0];
    el.textContent = ''; el.appendChild(span);
    if (reduce) return;
    function next() {
      span.classList.add('out');
      setTimeout(function () {
        i = (i + 1) % list.length;
        span = document.createElement('span'); span.setAttribute('aria-hidden', 'true');
        span.textContent = list[i]; el.textContent = ''; el.appendChild(span);
      }, 380);
    }
    var t = null;
    function start() { if (!t) t = setInterval(next, 3000); }
    function stop() { clearInterval(t); t = null; }
    try {
      new IntersectionObserver(function (en) { en[0].isIntersecting ? start() : stop(); }).observe(el);
    } catch (e) { start(); }
  });

  /* ---- Health Tips gallery ---- */
  var fan = document.querySelector('.hh-fan');
  if (!fan) return;
  var sec = fan.closest('.hh-section');
  var slides = [].slice.call(fan.querySelectorAll('.hh-slide'));
  var caps = [].slice.call(sec.querySelectorAll('.hh-caps .hh-cap'));
  var prev = sec.querySelector('.hh-prev'), nxt = sec.querySelector('.hh-next');
  var dotsEl = sec.querySelector('.hh-dots'), countEl = sec.querySelector('.hh-count');
  var page = 0, touched = false, timer = null;

  function size() {
    var w = window.innerWidth;
    return w > 900 ? 10 : w > 700 ? 8 : 5;
  }
  function pages() { return Math.max(1, Math.ceil(slides.length / size())); }
  function activate(el) {
    var k = slides.indexOf(el);
    slides.forEach(function (s) { s.classList.toggle('is-active', s === el); });
    caps.forEach(function (c, n) { c.classList.toggle('is-active', n === k); });
  }
  function show(p, animate) {
    var sz = size(), total = pages();
    page = Math.min(Math.max(p, 0), total - 1);
    var from = page * sz, to = Math.min(from + sz, slides.length);
    slides.forEach(function (s, n) { s.hidden = !(n >= from && n < to); });
    fan.style.setProperty('--n', to - from);
    activate(slides[from]);
    prev.disabled = page === 0; nxt.disabled = page === total - 1;
    dotsEl.innerHTML = '';
    for (var d = 0; d < total; d++) { var i = document.createElement('i'); if (d === page) i.className = 'on'; dotsEl.appendChild(i); }
    countEl.textContent = (from + 1) + '–' + to + ' of ' + slides.length;
    if (animate && !reduce) { fan.classList.remove('hh-turn'); void fan.offsetWidth; fan.classList.add('hh-turn'); }
  }
  function visible() { return slides.filter(function (s) { return !s.hidden; }); }

  slides.forEach(function (s) {
    s.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { touched = true; activate(s); } });
    s.addEventListener('focus', function () { try { if (s.matches(':focus-visible')) activate(s); } catch (e) { activate(s); } });
    s.addEventListener('click', function (e) {
      touched = true;
      if (!s.classList.contains('is-active')) { e.preventDefault(); activate(s); }
    });
    s.addEventListener('keydown', function (e) {
      var v = visible(), i = v.indexOf(s);
      var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
      if (d && v[i + d]) { e.preventDefault(); v[i + d].focus(); }
    });
  });
  prev.addEventListener('click', function () { touched = true; show(page - 1, true); });
  nxt.addEventListener('click', function () { touched = true; show(page + 1, true); });
  ['pointerdown', 'keydown', 'focusin'].forEach(function (ev) { sec.addEventListener(ev, function () { touched = true; }); });

  sec.classList.add('hh-js');
  show(0, false);
  var rs; window.addEventListener('resize', function () {
    clearTimeout(rs); rs = setTimeout(function () {
      var first = slides.indexOf(visible()[0]); show(Math.floor(first / size()), false);
    }, 150);
  });

  /* Gentle fade-and-rise when the gallery scrolls into view; slow auto-tour until the visitor interacts */
  try {
    if ('IntersectionObserver' in window && !reduce) {
      fan.classList.add('hh-pre');
      new IntersectionObserver(function (en) {
        if (en[0].isIntersecting) {
          fan.classList.remove('hh-pre');
          if (!timer) timer = setInterval(function () {
            if (touched) { clearInterval(timer); return; }
            var v = visible(), i = v.findIndex(function (s) { return s.classList.contains('is-active'); });
            if (i < v.length - 1) activate(v[i + 1]);
            else if (page < pages() - 1) show(page + 1, true);
            else show(0, true);
          }, 4200);
        } else if (timer) { clearInterval(timer); timer = null; }
      }, { threshold: 0.35 }).observe(fan);
    }
  } catch (err) { fan.classList.remove('hh-pre'); }
})();
