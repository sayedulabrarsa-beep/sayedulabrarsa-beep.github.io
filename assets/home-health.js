/* Homepage Health Tips: hover-expand gallery. Plain JS, no libraries. */
(function () {
  var fan = document.querySelector('.hh-fan');
  if (!fan) return;
  var slides = [].slice.call(fan.querySelectorAll('.hh-slide'));
  var caps = [].slice.call(document.querySelectorAll('.hh-caps .hh-cap'));
  function activate(el) {
    var k = slides.indexOf(el);
    slides.forEach(function (s) { s.classList.toggle('is-active', s === el); });
    caps.forEach(function (c, n) { c.classList.toggle('is-active', n === k); });
  }
  slides.forEach(function (s, i) {
    s.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') activate(s); });
    s.addEventListener('focus', function () { try { if (s.matches(':focus-visible')) activate(s); } catch (e) { activate(s); } });
    s.addEventListener('click', function (e) {
      if (!s.classList.contains('is-active')) { e.preventDefault(); activate(s); }
    });
    s.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
      if (d && slides[i + d]) { e.preventDefault(); slides[i + d].focus(); }
    });
  });
  /* Gentle fade-and-rise when the gallery scrolls into view (as in the original design) */
  try {
    if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      fan.classList.add('hh-pre');
      var io = new IntersectionObserver(function (en) {
        if (en[0].isIntersecting) { fan.classList.remove('hh-pre'); io.disconnect(); }
      }, { threshold: 0.15 });
      io.observe(fan);
    }
  } catch (err) { fan.classList.remove('hh-pre'); }
})();
