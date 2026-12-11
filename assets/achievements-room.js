/* Achievements page interactions: details dialog, stat count-up, certificate rail,
   career-journey panel, scroll reveal. Plain JS, no dependencies. */
(function () {
  'use strict';
  var d = document;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var LL = 'LinkedIn Learning';
  var ITEMS = {
    'tro-pr': {
      k: 'Trophy', t: 'Best Productive, 1st (General-A)',
      p: 'Trophy from the Annual PMD Iconic Award 2025.',
      rows: [['Award', 'Annual PMD Iconic Award 2025'], ['Position', '1st, General-A'], ['Company', 'Opsonin Pharma Ltd.']],
      img: ['/assets/img/certificates/pmd-iconic-award-2025-best-productive-trophy-sayedul-abrar.webp', 'PMD Iconic Award 2025 Best Productive 1st trophy of Sayedul Abrar', 1086, 1448],
      href: ['/assets/img/certificates/pmd-iconic-award-2025-best-productive-trophy-sayedul-abrar.webp', 'Open full size']
    },
    'awd-pr': {
      k: 'Award certificate', t: 'Best Productive, 1st (General-A)',
      p: 'Award certificate. The signature section is not shown.',
      rows: [['Award', 'Annual PMD Iconic Award 2025'], ['Position', '1st, General-A'], ['Company', 'Opsonin Pharma Ltd.']],
      img: ['/assets/img/certificates/pmd-iconic-award-2025-best-productive-award-sayedul-abrar-w900.webp', 'Annual PMD Iconic Award 2025 Best Productive certificate of Sayedul Abrar', 900, 525],
      href: ['/assets/img/certificates/pmd-iconic-award-2025-best-productive-award-sayedul-abrar.webp', 'Open full size']
    },
    'tro-in': {
      k: 'Trophy', t: 'Best Innovative, 1st (General-A)',
      p: 'Trophy from the Annual PMD Iconic Award 2025.',
      rows: [['Award', 'Annual PMD Iconic Award 2025'], ['Position', '1st, General-A'], ['Company', 'Opsonin Pharma Ltd.']],
      img: ['/assets/img/certificates/pmd-iconic-award-2025-best-innovative-trophy-sayedul-abrar.webp', 'PMD Iconic Award 2025 Best Innovative 1st trophy of Sayedul Abrar', 1086, 1448],
      href: ['/assets/img/certificates/pmd-iconic-award-2025-best-innovative-trophy-sayedul-abrar.webp', 'Open full size']
    },
    'awd-in': {
      k: 'Award certificate', t: 'Best Innovative, 1st (General-A)',
      p: 'Award certificate. The signature section is not shown.',
      rows: [['Award', 'Annual PMD Iconic Award 2025'], ['Position', '1st, General-A'], ['Company', 'Opsonin Pharma Ltd.']],
      img: ['/assets/img/certificates/pmd-iconic-award-2025-best-innovative-award-sayedul-abrar-w900.webp', 'Annual PMD Iconic Award 2025 Best Innovative certificate of Sayedul Abrar', 900, 525],
      href: ['/assets/img/certificates/pmd-iconic-award-2025-best-innovative-award-sayedul-abrar.webp', 'Open full size']
    },
    'cert-jobutsob': {
      k: 'Certificate of appreciation', t: 'Futurenation-DIU Job Utsob 2022',
      p: 'For leading volunteers as an active Team Leader.',
      rows: [['Role', 'Team Leader of Volunteers'], ['Date', '1–3 December 2022'], ['Venue', 'Daffodil International University']],
      img: ['/assets/img/certificates/futurenation-diu-job-utsob-2022-team-leader-sayedul-abrar.webp', 'Certificate of appreciation, Job Utsob 2022, awarded to Sayedul Abrar', 1086, 1448],
      href: ['/assets/img/certificates/futurenation-diu-job-utsob-2022-team-leader-sayedul-abrar.webp', 'Open full size']
    },
    'cert-publication': {
      k: 'Academic recognition', t: 'Scholarly Publication Recognition',
      p: 'For publication in reputed indexed journals.',
      rows: [['Issuer', 'Faculty of Graduate Studies, DIU'], ['Year', '2022']],
      img: ['/assets/img/certificates/diu-scholarly-publication-2022-sayedul-abrar.webp', 'Scholarly publication recognition certificate awarded to Sayedul Abrar', 1448, 1086],
      href: ['/assets/img/certificates/diu-scholarly-publication-2022-sayedul-abrar.webp', 'Open full size']
    },
    'award-productive': {
      k: 'Annual PMD Iconic Award · 2025', t: 'Best Productive – 1st (General-A)',
      p: 'Recognising outstanding performance in product management.',
      rows: [['Result', '1st place'], ['Organisation', 'Opsonin Pharma Ltd. · Product Management Department'], ['Year', '2025']],
      go: ['awards', 'See the award details']
    },
    'award-innovative': {
      k: 'Annual PMD Iconic Award · 2025', t: 'Best Innovative – 1st (General-A)',
      p: 'Recognising excellence in innovation and idea execution.',
      rows: [['Result', '1st place'], ['Organisation', 'Opsonin Pharma Ltd. · Product Management Department'], ['Year', '2025']],
      go: ['awards', 'See the award details']
    },
    'trainings': {
      k: 'Hands-on experience', t: 'Specialized trainings and workshops',
      p: 'A selection of the trainings and workshops listed on the Learning page.',
      list: [
        'Strategic AI for Pharma Marketing Professionals, organised by Opsonin Pharma Limited, facilitated by myAi (8 & 9 Dec 2026)',
        'AI for Healthcare Professionals, MedNextor (certificate of participation)',
        'Mastering Presentation Skills for Effective Brand Communication (Briddhi, organised by Opsonin Pharma)',
        'Strategic Marketing and Brand Management Workshop, Navana Pharmaceuticals PLC & TOSS (19–20 Oct 2024)',
        'Setting and Achieving Focus, Goals and Targets, GoEdu.ac with Skill.jobs & HRDI (28 Jan 2021)',
        'Training on Herbal Medicine and Innovative Packaging, Universitas Airlangga (16 Jul 2021)'
      ],
      href: ['/learning/', 'Open the full Learning record']
    },
    'cert-myai': {
      k: 'Certificate of participation', t: 'Strategic AI for Pharma Marketing Professionals',
      p: 'Two-day training on using AI strategically in pharma marketing.',
      rows: [['Organised by', 'Opsonin Pharma Limited'], ['Facilitated by', 'myAi'], ['Date', '8 & 9 December 2026'], ['Venue', 'Dhaka, Bangladesh'], ['Format', '2-day training']],
      img: ['/assets/img/certificates/myai-strategic-ai-for-pharma-marketing-certificate-sayedul-abrar-w900.webp', 'Certificate of participation for the two-day training Strategic AI for Pharma Marketing Professionals, organised by Opsonin Pharma Limited and facilitated by myAi, awarded to Sayedul Abrar', 900, 639],
      href: ['/assets/img/certificates/myai-strategic-ai-for-pharma-marketing-certificate-sayedul-abrar.webp', 'Open the full-size certificate']
    },
    'cert-mednextor': {
      k: 'Certificate of participation', t: 'Artificial Intelligence for Healthcare Professionals',
      p: 'Advanced Medical Training by MedNextor.',
      rows: [['Issuer', 'MedNextor'], ['Format', '6 modules, 50 lessons'], ['Duration', '6 h 52 min']],
      img: ['/assets/img/certificates/mednextor-ai-for-healthcare-professionals-certificate-sayedul-abrar-w900.webp', 'Certificate of participation from MedNextor, Artificial Intelligence for Healthcare Professionals, awarded to Sayedul Abrar', 900, 636],
      href: ['/assets/img/certificates/mednextor-ai-for-healthcare-professionals-certificate-sayedul-abrar.webp', 'Open the full-size certificate']
    },
    'cert-genai': {
      k: 'Course', t: 'Generative AI in Healthcare: Transforming Bedside Outcomes',
      p: 'Generative AI applied to healthcare and patient outcomes.',
      rows: [['Platform', LL], ['Completed', 'Apr 2026']], href: ['/learning/ai-emerging-technology/', 'See AI & Emerging Technology courses']
    },
    'cert-ppt': {
      k: 'Learning path', t: 'Master Microsoft PowerPoint',
      p: 'PowerPoint design, storytelling and data visualisation.',
      rows: [['Platform', LL], ['Affiliation', 'Microsoft'], ['Completed', 'Sep 2025'], ['Duration', '9 h 32 min']],
      img: ['/assets/img/certificates/master-microsoft-powerpoint-certificate-sayedul-abrar-w900.webp', 'Master Microsoft PowerPoint certificate awarded to Sayedul Abrar', 900, 695],
      href: ['/learning/data-microsoft-office/', 'See Data & Microsoft Office courses']
    },
    'cert-excel': {
      k: 'Learning path', t: 'Master Microsoft Excel',
      p: 'Excel from formulas to dashboards, Power Query and VBA.',
      rows: [['Platform', LL], ['Affiliation', 'Microsoft'], ['Completed', 'Sep 2025'], ['Duration', '14 h 54 min']],
      img: ['/assets/img/certificates/master-microsoft-excel-certificate-sayedul-abrar-w900.webp', 'Master Microsoft Excel certificate awarded to Sayedul Abrar', 900, 695],
      href: ['/learning/data-microsoft-office/', 'See Data & Microsoft Office courses']
    },
    'cert-speaking': {
      k: 'Learning path', t: 'Public Speaking Skills Professional Certificate',
      p: 'Public speaking skills path by Toastmasters International.',
      rows: [['Platform', LL], ['Affiliation', 'Toastmasters International'], ['Completed', 'Sep 2025']],
      img: ['/assets/img/certificates/public-speaking-toastmasters-certificate-sayedul-abrar-w900.webp', 'Public Speaking Skills certificate awarded to Sayedul Abrar', 900, 695],
      href: ['/learning/leadership-communication/', 'See Leadership & Communication courses']
    },
    'cert-pharmaai': {
      k: 'Course', t: 'How AI Is Transforming Pharma: From R&D to Care Delivery',
      p: 'How AI is changing pharma, from research to care delivery.',
      rows: [['Platform', LL], ['Completed', 'Sep 2025']], href: ['/learning/ai-emerging-technology/', 'See AI & Emerging Technology courses']
    },
    'cert-marketing': {
      k: 'Course', t: 'Introduction to Marketing',
      p: 'Marketing foundations from Wharton Online.',
      rows: [['Platform', 'Coursera'], ['Affiliation', 'Wharton Online, University of Pennsylvania']],
      img: ['/assets/img/certificates/introduction-to-marketing-certificate-sayedul-abrar-w900.webp', 'Introduction to Marketing certificate awarded to Sayedul Abrar', 900, 695],
      href: ['/learning/marketing-brand-strategy/', 'See Marketing & Brand Strategy courses']
    }
  };

  var NODES = [
    { t: 'Pharmacy Graduate', s: 'Daffodil International University',
      p: 'Studied Pharmacy at Daffodil International University. Early roles covered community pharmacy, how medicines are made and how their quality is checked.',
      a: ['/about/', 'Read the full story'] },
    { t: 'Brand Executive', s: 'Navana Pharmaceuticals PLC',
      p: 'Worked as a Brand Executive in Strategic Brand Management, on NSAID and Vitamins & Minerals brands including Malifa, Megamag and Loxodol.',
      a: ['/about/', 'Read the full story'] },
    { t: 'Product Executive', s: 'Opsonin Pharma Ltd. · Product Management Department',
      p: 'Joined Opsonin Pharma Ltd. as a Product Executive in January 2025, building brands and planning campaigns from market and prescription trends.',
      a: ['/about/', 'Read the full story'] },
    { t: 'Dual Recognition', s: 'Annual PMD Iconic Award 2025',
      p: 'First place in both Best Productive (General-A) and Best Innovative (General-A) at the Annual PMD Iconic Award 2025.',
      go: ['awards', 'See the awards'] },
    { t: 'Brand Milestone', s: 'Established a 1 Cr brand within 8 months',
      p: 'Established a 1 Cr brand within eight months.',
      a: ['/portfolio/', 'See the portfolio'] }
  ];

  /* ---------- dialog ---------- */
  var dlg = $('#ar-dialog'), body = dlg && $('.ar-d-body', dlg), lastFocus = null;
  function el(tag, cls, txt) { var e = d.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function openItem(id, trigger) {
    var it = ITEMS[id]; if (!it || !dlg) return;
    lastFocus = trigger || d.activeElement;
    body.textContent = '';
    body.appendChild(el('p', 'ar-d-k', it.k));
    var h = el('h3', 'ar-d-t', it.t); h.id = 'ar-d-title'; body.appendChild(h);
    if (it.p) body.appendChild(el('p', 'ar-d-p', it.p));
    if (it.img) { var im = new Image(); im.src = it.img[0]; im.alt = it.img[1]; im.width = it.img[2]; im.height = it.img[3]; im.className = 'ar-d-img'; body.appendChild(im); }
    if (it.rows) { var dl = el('dl', 'ar-d-rows'); it.rows.forEach(function (r) { dl.appendChild(el('dt', null, r[0])); dl.appendChild(el('dd', null, r[1])); }); body.appendChild(dl); }
    if (it.list) { var ul = el('ul', 'ar-d-list'); it.list.forEach(function (x) { ul.appendChild(el('li', null, x)); }); body.appendChild(ul); }
    if (it.href) { var a = el('a', 'ar-d-a', it.href[1] + ' →'); a.href = it.href[0]; if (it.href[0].indexOf('/assets/') === 0) { a.target = '_blank'; a.rel = 'noopener'; } body.appendChild(a); }
    if (it.go) { var g = el('button', 'ar-d-a', it.go[1] + ' →'); g.type = 'button'; g.addEventListener('click', function () { dlg.close(); goTo(it.go[0]); }); body.appendChild(g); }
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
  }
  if (dlg) {
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function () { if (lastFocus && lastFocus.focus) lastFocus.focus(); });
  }

  /* ---------- go to a section, with a gentle highlight ---------- */
  function goTo(id, node) {
    var t = d.getElementById(id); if (!t) return;
    t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    t.classList.remove('ar-flash'); void t.offsetWidth; t.classList.add('ar-flash');
    setTimeout(function () { t.classList.remove('ar-flash'); }, 1600);
    if (node != null) setTimeout(function () { selectNode(+node, true); }, reduce ? 0 : 450);
  }

  /* ---------- career journey ---------- */
  var panel = $('#ar-jpanel'), nodeBtns = $$('.ar-nodes button');
  function selectNode(i, forceOpen) {
    var btn = nodeBtns[i]; if (!btn || !panel) return;
    var wasOpen = btn.getAttribute('aria-selected') === 'true';
    nodeBtns.forEach(function (b) { b.setAttribute('aria-selected', 'false'); });
    if (wasOpen && !forceOpen) { panel.hidden = true; return; }
    btn.setAttribute('aria-selected', 'true');
    var n = NODES[i];
    panel.textContent = '';
    panel.setAttribute('aria-labelledby', btn.id);
    panel.appendChild(el('p', 'ar-jp-k', 'Step ' + (i + 1) + ' of ' + NODES.length));
    panel.appendChild(el('h3', 'ar-jp-t', n.t));
    panel.appendChild(el('p', 'ar-jp-s', n.s));
    panel.appendChild(el('p', 'ar-jp-p', n.p));
    if (n.a) { var a = el('a', 'ar-d-a', n.a[1] + ' →'); a.href = n.a[0]; panel.appendChild(a); }
    if (n.go) { var g = el('button', 'ar-d-a', n.go[1] + ' →'); g.type = 'button'; g.addEventListener('click', function () { goTo(n.go[0]); }); panel.appendChild(g); }
    panel.hidden = false;
    panel.classList.remove('ar-pop'); void panel.offsetWidth; panel.classList.add('ar-pop');
  }
  nodeBtns.forEach(function (b) { b.addEventListener('click', function () { selectNode(+b.getAttribute('data-node')); }); });

  /* ---------- delegated clicks ---------- */
  d.addEventListener('click', function (e) {
    var o = e.target.closest && e.target.closest('[data-open]');
    if (o) { e.preventDefault(); openItem(o.getAttribute('data-open'), o); return; }
    var g = e.target.closest && e.target.closest('[data-go]');
    if (g) { e.preventDefault(); goTo(g.getAttribute('data-go'), g.getAttribute('data-node')); }
  });

  /* ---------- certificate rail arrows ---------- */
  var track = $('.ar-certs-track');
  function step(dir) { if (track) track.scrollBy({ left: dir * Math.max(240, track.clientWidth * 0.8), behavior: reduce ? 'auto' : 'smooth' }); }
  var pv = $('.ar-prev'), nx = $('.ar-next');
  if (pv) pv.addEventListener('click', function () { step(-1); });
  if (nx) nx.addEventListener('click', function () { step(1); });

  /* ---------- count-up + reveal ---------- */
  var main = $('main.awards-page');
  if (!('IntersectionObserver' in window) || reduce) return;
  main.classList.add('ar-js');
  var rv = $$('.ar-stats li, .ar-cert, .ar-nodes li, .award-feature, .rf-tiles li, .aw2-gallery figure, .awards-timeline-item, .ar-certs-label, .ar-journey-label');
  rv.forEach(function (n, i) { n.classList.add('ar-rv'); n.style.setProperty('--i', (i % 6)); });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('ar-in'); io.unobserve(x.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  rv.forEach(function (n) { io.observe(n); });

  var counts = $$('[data-count]');
  var cio = new IntersectionObserver(function (es) {
    es.forEach(function (x) {
      if (!x.isIntersecting) return; cio.unobserve(x.target);
      var end = +x.target.getAttribute('data-count'), t0 = null;
      (function tick(t) { if (t0 === null) t0 = t; var p = Math.min(1, (t - t0) / 1100); x.target.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); })(performance.now());
    });
  }, { threshold: 0.6 });
  counts.forEach(function (c) { c.textContent = '0'; cio.observe(c); });
})();
