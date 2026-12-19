/* Health Tips page only. Builds, from the article cards already on the page (kept current by the
   site's auto-update), the hero article cards, the topic wheel, the 3D ring and the paged article list.
   A new article appears everywhere by itself. */
(function () {
  var hero = document.querySelector('.htx-hero');
  var wheel = document.getElementById('htx-wheel');
  if (!hero) return;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- read the articles from the cards ---- */
  var arts = [];
  document.querySelectorAll('.pb-featured-grid .pb-feature-card').forEach(function (c) {
    var a = c.querySelector('h3 a'); if (!a) return;
    var img = c.querySelector('.pb-card-image img');
    var bn = c.querySelector('.pb-bangla-link');
    var metaFull = ((c.querySelector('.pb-card-meta') || {}).textContent || '').replace(/\s+/g, ' ').trim();
    var href = a.getAttribute('href');
    arts.push({
      el: c, href: href, slug: href.replace(/\/+$/, '').split('/').pop(), title: a.textContent.trim(),
      img: img ? img.getAttribute('src') : '', alt: img ? img.getAttribute('alt') : '',
      bn: bn ? bn.getAttribute('href') : '', meta: metaFull.split('·')[0].trim().toUpperCase(), metaFull: metaFull.toUpperCase()
    });
  });
  if (!arts.length) return;

  /* ---- 1. hero cards: every article, full thumbnail, Previous / Next ---- */
  var feat = hero.querySelector('.htx-feat-track');
  if (feat) {
    feat.innerHTML = arts.map(function (x, i) {
      return '<li><a class="htx-fcard" href="' + x.href + '"><span class="im"><img src="' + x.img + '" alt="' + esc(x.alt || x.title) + '" width="1200" height="630" loading="' + (i < 4 ? 'eager' : 'lazy') + '" decoding="async"></span><small>' + esc(x.metaFull) + '</small><b>' + esc(x.title) + '</b></a></li>';
    }).join('');
    var prev = hero.querySelector('.htx-prev'), next = hero.querySelector('.htx-next'), cnt = hero.querySelector('.htx-count');
    var item = function () { var li = feat.firstElementChild; return li ? li.getBoundingClientRect().width + 18 : 1; };
    var upd = function () {
      var per = Math.max(1, Math.round(feat.clientWidth / item())), first = Math.round(feat.scrollLeft / item());
      cnt.textContent = (first + 1) + '–' + Math.min(arts.length, first + per) + ' / ' + arts.length;
      prev.disabled = feat.scrollLeft < 4; next.disabled = feat.scrollLeft + feat.clientWidth > feat.scrollWidth - 4;
    };
    prev.addEventListener('click', function () { feat.scrollBy({ left: -feat.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); });
    next.addEventListener('click', function () { feat.scrollBy({ left: feat.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); });
    feat.addEventListener('scroll', function () { requestAnimationFrame(upd); }, { passive: true });
    window.addEventListener('resize', upd); upd();
  }

  /* ---- 3. 3D picture ring (drag to spin, tap to read) ---- */
  var ringBox = document.querySelector('.htx-ring3d'), cyl = ringBox && ringBox.querySelector('.htx-cyl');
  if (ringBox && cyl) {
    var pics = arts.filter(function (x) { return x.img; }), real = pics.length;
    while (pics.length && pics.length < 18) pics = pics.concat(pics);      /* keep the ring full when there are few articles */
    pics = pics.slice(0, 72);
    var N = pics.length;
    cyl.innerHTML = pics.map(function (x, i) {
      var dup = i >= real;
      return '<a class="htx-card" href="' + x.href + '"' + (dup ? ' aria-hidden="true" tabindex="-1"' : '') + ' title="' + esc(x.title) + '">' +
        '<img class="f" src="' + x.img + '" alt="' + (dup ? '' : esc(x.alt || x.title)) + '" loading="lazy" decoding="async">' +
        '<img class="b" src="' + x.img + '" alt="" aria-hidden="true" loading="lazy" decoding="async"><s></s></a>';
    }).join('');
    var cards = [].slice.call(cyl.children), ang = 0, R = 0, drag = null, moved = 0, hover = false, seen = false, vel = 0;
    var size = function () {
      var w = ringBox.clientWidth, cw = w < 640 ? w * 0.42 : Math.max(150, Math.min(220, w * 0.15));
      ringBox.style.setProperty('--cw', cw + 'px');
      R = Math.max(w * 0.42, (cw + 8) * N / (2 * Math.PI));
      ringBox.style.setProperty('--R', R + 'px');
      ringBox.style.height = Math.round(cw * 0.95 + R * 0.2) + 'px';
      cyl.style.top = '50%';
      requestAnimationFrame(fitRing);
    };
    var fitRing = function () {          /* size the box to the pictures so nothing is cut off */
      draw();
      var bx = ringBox.getBoundingClientRect(), lo = 1e9, hi = -1e9;
      cards.forEach(function (c) { var r = c.getBoundingClientRect(); if (r.width) { lo = Math.min(lo, r.top); hi = Math.max(hi, r.bottom); } });
      if (hi < lo) return;
      var pad = 18, h = hi - lo + pad * 2, cy = parseFloat(getComputedStyle(cyl).top);
      cyl.style.top = (cy - (lo - bx.top) + pad) + 'px';
      ringBox.style.height = Math.round(h) + 'px';
    };
    size(); window.addEventListener('resize', size);
    ringBox.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hover = true; });
    ringBox.addEventListener('pointerleave', function () { hover = false; });
    ringBox.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, a: ang, t: e.clientX }; moved = 0; ringBox.classList.add('is-drag'); });
    window.addEventListener('pointermove', function (e) { if (!drag) return; moved = Math.abs(e.clientX - drag.x); vel = (e.clientX - drag.t) * 0.1; drag.t = e.clientX; ang = drag.a + (e.clientX - drag.x) * 0.2; });
    window.addEventListener('pointerup', function () { drag = null; ringBox.classList.remove('is-drag'); });
    ringBox.addEventListener('click', function (e) { if (moved > 6) { e.preventDefault(); moved = 0; } }, true);
    ringBox.addEventListener('dragstart', function (e) { e.preventDefault(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { seen = en[0].isIntersecting; }).observe(ringBox); else seen = true;
    var draw = function () {
      cards.forEach(function (c, i) {
        var th = i * 360 / N + ang, z = Math.cos(th * Math.PI / 180);
        c.style.transform = 'rotateY(' + th + 'deg) translateZ(' + R + 'px)';
        c.style.setProperty('--dim', (0.6 - 0.6 * Math.max(0, z)).toFixed(3));
        c.style.zIndex = Math.round(z * 100) + 100;
      });
    };
    fitRing();
    (function spin() {
      if (seen) {
        if (!drag) { ang += vel; vel *= 0.94; if (!hover && !reduce) ang -= 0.05; }   /* front cards travel right to left */
        draw();
      }
      requestAnimationFrame(spin);
    })();
  }

  /* ---- topic groups (matched by article slug, then by card category) ---- */
  var G = [
    { k: 'Outbreaks', kick: 'Outbreak alerts', h: 'Know the signs before it spreads.', t: 'Dengue, Mpox, Nipah and flu explained simply: what to look for, how it spreads and when to go to hospital.', bn: 'ডেঙ্গু, এমপক্স, নিপাহ ও ফ্লু: লক্ষণ, ছড়ানো আর কখন হাসপাতালে যাবেন', re: /dengue-(danger|still)|mpox|nipah|(^|-)flu(-|$)|wastewater|outbreak/, m: /DISEASE AWARENESS|SEASONAL ALERT/ },
    { k: 'Children', kick: 'Child health', h: 'Small bodies, early warning signs.', t: 'Fever, rash, fast breathing and diarrhoea in children: what is normal and when to see a doctor quickly.', bn: 'শিশুর জ্বর, র‍্যাশ, শ্বাসকষ্ট ও ডায়রিয়া: কখন দ্রুত ডাক্তার দেখাবেন', re: /child|measles|bronchiolitis|baby|diarrhoea-in-children/, m: /CHILD HEALTH/ },
    { k: 'Home care', kick: 'Home care', h: 'Do the right thing at home.', t: 'First steps you can take at home for diarrhoea, food poisoning, winter skin and dusty air, and when home care is not enough.', bn: 'ঘরে প্রথম যা করবেন, আর কখন ঘরের যত্ন যথেষ্ট নয়', re: /ors|food-poisoning|dry-skin|air-pollution/, m: /HOME CARE|SKIN CARE|WINTER ALERT/ },
    { k: 'Daily health', kick: 'Everyday health', h: 'Everyday health, in plain words.', t: 'Blood pressure, diabetes, acidity and supplements explained without hard words.', bn: 'প্রেশার, ডায়াবেটিস, অ্যাসিডিটি ও ভিটামিন — সহজ কথায়', re: /blood-pressure|diabetes|heartburn|vitamin|supplement/, m: /EVERYDAY HEALTH|HEART HEALTH|DIGESTIVE HEALTH/ },
    { k: 'Basics', kick: 'Health basics', h: 'Take it the right way.', t: 'Simple timing and food rules for iron tablets and acid medicines, and the mistakes people often make.', bn: 'আয়রন ট্যাবলেট ও অ্যাসিডের ওষুধ খাওয়ার সঠিক সময় ও নিয়ম', re: /iron|ppi/, m: /HEALTH BASICS/ },
    { k: 'Safe use', kick: 'Medicine safety', h: 'Use medicines safely.', t: 'Antibiotics, cough syrup, fake medicines and weight-loss injections: what to know before you take them.', bn: 'অ্যান্টিবায়োটিক, কাশির সিরাপ, নকল ওষুধ ও ওজন কমানোর ইনজেকশন', re: /antibiotic|cold-cough|fake-medicine|weight-loss|medicines-safely/, m: /MEDICINE SAFETY/ },
    { k: 'Labels', kick: 'Medicine basics', h: 'Understand what is on the box.', t: 'Generic vs brand, prescription vs OTC, expiry dates and how to read a medicine label.', bn: 'জেনেরিক বনাম ব্র্যান্ড, প্রেসক্রিপশন বনাম ওটিসি, মেয়াদ ও লেবেল পড়া', re: /drug-vs-medicine|generic-name|prescription-vs-otc|medicine-label|expiry/, m: /MEDICINE BASICS/ },
    { k: 'Medicines', kick: 'Common medicines', h: 'Common medicines, clearly explained.', t: 'What everyday medicines are used for, how to take them and which warnings to watch for.', bn: 'প্রতিদিনের পরিচিত ওষুধ: কীসের জন্য, কীভাবে খাবেন, কী খেয়াল রাখবেন', re: /paracetamol|cetirizine|fexofenadine|montelukast|omeprazole/, m: /PHARMACOLOGY BASICS/ }
  ];
  G.forEach(function (g) { g.items = []; });
  arts.forEach(function (a) {
    var g = G.filter(function (g) { return g.re.test(a.slug); })[0] || G.filter(function (g) { return g.m.test(a.meta); })[0] || G[3];
    g.items.push(a);
  });
  G = G.filter(function (g) { return g.items.length; });
  var n = G.length;
  var tcount = document.getElementById('htx-topics'); if (tcount) tcount.textContent = n;

  function listHTML(g) {
    return '<ul class="htx-list">' + g.items.map(function (a) {
      return '<li><a class="htx-go" href="' + a.href + '"><b>' + esc(a.title) + '</b></a>' + (a.bn ? '<a class="htx-bnlink" lang="bn" href="' + a.bn + '" aria-label="বাংলায় পড়ুন: ' + esc(a.title) + '">বাংলা</a>' : '') + '</li>';
    }).join('') + '</ul>';
  }
  function panelHTML(g, i, tag) {
    return '<div class="htx-wrap"><p class="htx-panel-kick">[ Health tips · ' + pad(i + 1) + ' ' + esc(g.kick) + ' ]</p><' + tag + '>' + esc(g.h) + '</' + tag + '><p class="htx-panel-text">' + esc(g.t) + '</p><p class="htx-panel-bn" lang="bn">' + esc(g.bn) + '</p>' + listHTML(g) + '</div>';
  }


  /* ---- 4. all articles: topic filter + Previous / Next pages ---- */
  var grid = document.querySelector('.pb-featured-grid');
  if (grid) {
    var box = grid.parentNode, status = document.querySelector('.pb-list-toolbar p');
    var fil = document.createElement('div'); fil.className = 'htx-filters'; fil.setAttribute('role', 'group'); fil.setAttribute('aria-label', 'Filter articles by topic');
    fil.innerHTML = '<button type="button" class="htx-chip" data-g="-1" aria-pressed="true">All<span>' + arts.length + '</span></button>' +
      G.map(function (g, i) { return '<button type="button" class="htx-chip" data-g="' + i + '" aria-pressed="false">' + esc(g.k) + '<span>' + g.items.length + '</span></button>'; }).join('');
    box.insertBefore(fil, grid);
    var pg = document.createElement('nav'); pg.className = 'htx-pager'; pg.setAttribute('aria-label', 'Article pages');
    pg.innerHTML = '<button type="button" class="htx-arrow htx-pprev">← Previous</button><div class="htx-pages"></div><button type="button" class="htx-arrow htx-pnext">Next →</button><p class="htx-showing" role="status"></p>';
    grid.parentNode.insertBefore(pg, grid.nextSibling);
    var pages = pg.querySelector('.htx-pages'), showing = pg.querySelector('.htx-showing'), page = 0, gsel = -1;
    var perPage = function () { return window.innerWidth < 700 ? 4 : 6; };
    var list = function () { return gsel < 0 ? arts : G[gsel].items; };
    var show = function (scroll) {
      var l = list(), per = perPage(), total = Math.max(1, Math.ceil(l.length / per));
      page = Math.max(0, Math.min(page, total - 1));
      var on = l.slice(page * per, page * per + per);
      arts.forEach(function (a) { a.el.classList.toggle('is-off', on.indexOf(a) < 0); });
      pages.innerHTML = Array.apply(null, { length: total }).map(function (_, i) { return '<button type="button" class="htx-pg" data-p="' + i + '"' + (i === page ? ' aria-current="page"' : '') + ' aria-label="Page ' + (i + 1) + '">' + (i + 1) + '</button>'; }).join('');
      pg.querySelector('.htx-pprev').disabled = page === 0;
      pg.querySelector('.htx-pnext').disabled = page >= total - 1;
      var txt = 'Showing ' + (page * per + 1) + '–' + (page * per + on.length) + ' of ' + l.length + ' articles';
      showing.textContent = txt; if (status) status.textContent = l.length + ' articles · English + বাংলা';
      if (scroll) box.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    };
    pg.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.classList.contains('htx-pprev')) page--; else if (b.classList.contains('htx-pnext')) page++; else if (b.dataset.p) page = +b.dataset.p; else return;
      show(true);
    });
    fil.addEventListener('click', function (e) {
      var b = e.target.closest('.htx-chip'); if (!b) return;
      gsel = +b.dataset.g; page = 0;
      fil.querySelectorAll('.htx-chip').forEach(function (c) { c.setAttribute('aria-pressed', c === b ? 'true' : 'false'); });
      show(false);
    });
    var lastPer = perPage();
    window.addEventListener('resize', function () { if (perPage() !== lastPer) { lastPer = perPage(); show(false); } });
    show(false);
  }

  if (!wheel) return;
  var stick = wheel.querySelector('.htx-stick');
  if (reduce) {               /* calm version: topics stacked, no wheel */
    wheel.classList.add('is-static');
    stick.innerHTML = G.map(function (g, i) { return '<div class="htx-static-group">' + panelHTML(g, i, 'h3') + '</div>'; }).join('');
    stick.querySelectorAll('.htx-static-group h3').forEach(function (h) { h.style.cssText = 'margin:0;font:500 clamp(1.9rem,5vw,3rem)/1.05 "Cormorant Garamond",Georgia,serif'; });
    return;
  }

  stick.innerHTML = '<div class="htx-intro"><p>[ Explore by topic ]</p><h2>Pick a topic. Find your answer.</h2></div>' +
    '<div class="htx-ring" aria-hidden="false"><svg aria-hidden="true"><circle/></svg>' +
    G.map(function (g, i) { return '<button type="button" class="htx-node" data-i="' + i + '"><i></i><span>' + pad(i + 1) + '. ' + esc(g.k) + '</span></button>'; }).join('') +
    '</div><div class="htx-panel" aria-live="polite"></div><p class="htx-hint">Scroll to turn the wheel ↓</p>';

  var circle = stick.querySelector('circle'), panel = stick.querySelector('.htx-panel');
  var intro = stick.querySelector('.htx-intro'), hint = stick.querySelector('.htx-hint');
  var nodes = [].slice.call(stick.querySelectorAll('.htx-node'));
  var spans = nodes.map(function (b) { return b.querySelector('span'); });
  var head = 0, W = 0, H = 0, step = 0, cur = -1, ticking = false, arcY = 0;

  function layout() {
    var hd = document.querySelector('header');
    head = hd && /sticky|fixed/.test(getComputedStyle(hd).position) ? hd.offsetHeight : 0;
    wheel.style.setProperty('--htx-head', head + 'px');
    W = stick.clientWidth; H = stick.clientHeight; step = Math.max(320, H * 0.75);
    wheel.style.height = (H + step * n + H * 0.15) + 'px';
    /* put the wheel's arc just below the tallest topic panel */
    var fit = function () {
      var mx = 0; G.forEach(function (g, i) { panel.innerHTML = panelHTML(g, i, 'h2'); mx = Math.max(mx, panel.offsetTop + panel.offsetHeight); });
      return mx;
    };
    wheel.classList.remove('is-compact');
    var mx = fit();
    if (mx + 70 > H - 30) { wheel.classList.add('is-compact'); mx = fit(); }
    arcY = Math.max(H * 0.7, Math.min(H - 30, mx + 70));
    cur = -1;
    render();
  }
  function ease(t) { return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function render() {
    ticking = false;
    var top = wheel.getBoundingClientRect().top - head;
    var raw = Math.max(0, Math.min(n, -top / step));
    var t = ease(Math.min(1, raw)), a = Math.max(0, Math.min(n - 1, raw - 1));
    var R0 = Math.min(W * 0.34, H * 0.25, 260), R1 = Math.max(230, Math.min(W * 0.6, 560));
    var cy0 = H * 0.6, cy1 = arcY + R1;
    var R = R0 + (R1 - R0) * t, cx = W / 2, cy = cy0 + (cy1 - cy0) * t;
    circle.setAttribute('cx', cx); circle.setAttribute('cy', cy); circle.setAttribute('r', R);
    var on = t > .5 ? Math.round(a) : -1, narrow = t < .5 && W < 560;
    wheel.classList.toggle('is-narrow', narrow);
    nodes.forEach(function (b, i) {
      var th = (-90 + (i - a * t) * 360 / n) * Math.PI / 180, dx = Math.cos(th), dy = Math.sin(th);
      var px = cx + R * dx, py = cy + R * dy;
      b.style.transform = 'translate(' + px + 'px,' + py + 'px)';
      var sp = spans[i], w = sp.offsetWidth, h = sp.offsetHeight;
      var gap = 16 + Math.abs(dx) * w / 2 + Math.abs(dy) * h / 2;
      var ox = dx * gap - w / 2, oy = dy * gap - h / 2;
      if (narrow) { ox = Math.max(8, Math.min(W - 8 - w, px - w / 2)) - px; oy = dy > .1 ? 14 : -14 - h; } /* small screens: labels above/below their dot, kept on screen */
      sp.style.transform = 'translate(' + ox + 'px,' + oy + 'px)';
      b.classList.toggle('is-on', i === on);
      var vis = py < H + 40 && py > -60;
      b.style.visibility = vis ? 'visible' : 'hidden';
      b.tabIndex = vis ? 0 : -1;
    });
    intro.style.opacity = Math.max(0, 1 - t * 2.2);
    panel.style.opacity = t > .55 ? Math.min(1, (t - .55) / .35) : 0;
    panel.style.visibility = t > .55 ? 'visible' : 'hidden';
    hint.style.opacity = t > .4 ? 0 : .8;
    var idx = Math.round(a);
    if (idx !== cur) {
      cur = idx; panel.innerHTML = panelHTML(G[idx], idx, 'h2');
      panel.classList.remove('is-swap'); void panel.offsetWidth; panel.classList.add('is-swap');
    }
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(render); } }
  nodes.forEach(function (b, i) {
    b.addEventListener('click', function () {
      var y = wheel.getBoundingClientRect().top + window.pageYOffset - head + step * (1 + i) + 2;
      window.scrollTo({ top: y, behavior: 'smooth' });
    });
  });
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', layout);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  layout();

  function pad(i) { return (i < 10 ? '0' : '') + i; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
})();
