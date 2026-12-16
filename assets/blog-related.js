(function(){
  'use strict';
  var main=document.querySelector('main');
  if(!main)return;
  /* Keep one related-article experience and ensure every article author card has its portrait. */
  Array.prototype.forEach.call(main.querySelectorAll('p'),function(p){
    var label=(p.textContent||'').trim().toLowerCase();
    if(label.indexOf('related reading:')===0||label.indexOf('সম্পর্কিত লেখা:')===0)p.remove();
  });
  Array.prototype.forEach.call(main.querySelectorAll('.author-card'),function(card){
    if(card.querySelector('img'))return;
    var img=document.createElement('img');
    img.className='author-avatar';
    img.src='/assets/img/sayedul-abrar.jpg';
    img.alt='Sayedul Abrar, pharmacist and Product Executive at Opsonin Pharma Ltd.';
    img.width=76;img.height=76;img.loading='lazy';img.decoding='async';
    card.insertBefore(img,card.firstChild);
  });
  if(document.querySelector('.ae-band'))return;
  var V='ae14-20261217';
  if(!document.querySelector('link[data-ae-style]')){
    var l=document.createElement('link');l.rel='stylesheet';l.href='/assets/article-end.css?v='+V;
    l.setAttribute('data-ae-style','');document.head.appendChild(l);
  }
  var B='/assets/img/blog/';
  /* slug: [tag_en, tag_bn, title_en, title_bn, desc_en, desc_bn, urlEn, urlBn, image, hasPaneBn] */
  var A={
    'drug-vs-medicine':['Pharmacy basics','ফার্মেসি বেসিক','Drug vs Medicine','ড্রাগ বনাম মেডিসিন','What the two words really mean in pharmacy.','ফার্মেসিতে শব্দ দুটির আসল অর্থ কী।','/health-tips/drug-vs-medicine/','/health-tips/drug-vs-medicine-bangla/',B+'drug-vs-medicine/drug-vs-medicine-thumbnail-w750.webp'],
    'generic-name-vs-brand-name':['Medicine labels','ওষুধের লেবেল','Generic Name vs Brand Name','জেনেরিক নাম বনাম ব্র্যান্ড নাম','Find the ingredient name on any medicine pack.','ওষুধের প্যাকে উপাদানের নাম কোথায় পাবেন।','/health-tips/generic-name-vs-brand-name/','/health-tips/generic-name-vs-brand-name-bangla/',B+'generic-brand/which-name-is-the-real-medicine-generic-vs-brand-thumbnail-w750.webp'],
    'expiry-date-vs-manufacturing-date-medicine':['Medicine safety','ওষুধের নিরাপত্তা','Expiry Date vs Manufacturing Date','মেয়াদোত্তীর্ণের তারিখ বনাম উৎপাদনের তারিখ','Read the dates printed on a medicine pack.','ওষুধের প্যাকের তারিখগুলো কীভাবে পড়বেন।','/health-tips/expiry-date-vs-manufacturing-date-medicine/','/health-tips/expiry-date-vs-manufacturing-date-medicine-bangla/',B+'expiry/expiry-thumbnail-1200x630-w750.webp'],
    'when-to-take-ppi-before-meals':['PPI guide','পিপিআই গাইড','When to Take a PPI','পিপিআই কখন খাবেন','Timing, common mistakes and missed doses.','সময়, সাধারণ ভুল ও ডোজ মিস হলে করণীয়।','/health-tips/when-to-take-ppi-before-meals/','/health-tips/when-to-take-ppi-before-meals-bangla/',B+'ppi-tablets/when-to-take-ppi-before-meals-thumbnail-16x9-w750.webp'],
    'heartburn-vs-acid-reflux-vs-gerd':['Digestive health','হজম স্বাস্থ্য','Heartburn vs Acid Reflux vs GERD','হার্টবার্ন, অ্যাসিড রিফ্লাক্স ও জিইআরডি','How these common conditions differ.','এই সাধারণ অবস্থাগুলোর পার্থক্য কী।','/health-tips/heartburn-vs-acid-reflux-vs-gerd/','/health-tips/heartburn-vs-acid-reflux-vs-gerd-bangla/',B+'reflux/reflux-card-w750.webp'],
    'how-to-take-iron-tablets-properly':['Practical medicine use','ওষুধ ব্যবহার','How to Take Iron Tablets Properly','আয়রন ট্যাবলেট সঠিকভাবে খাওয়ার নিয়ম','Timing, food and interaction considerations.','সময়, খাবার ও ইন্টারঅ্যাকশনের বিষয়।','/health-tips/how-to-take-iron-tablets-properly/','/health-tips/how-to-take-iron-tablets-properly-bangla/',B+'iron-tablets/how-to-take-iron-tablets-properly-timing-food-interactions-thumbnail-16x9-w750.webp'],
    'iron-deficiency-vs-anemia':['Iron & health','আয়রন ও স্বাস্থ্য','Iron Deficiency vs Anemia','আয়রনের ঘাটতি বনাম রক্তাল্পতা','Are they the same? A simple explanation.','দুটি কি একই? সহজ ব্যাখ্যা।','/health-tips/iron-deficiency-vs-anemia/','/health-tips/iron-deficiency-vs-anemia-bangla/',B+'iron-deficiency/iron-deficiency-vs-anemia-are-they-the-same-thumbnail-16x9-w750.webp'],
    'glucosamine-alzheimers-nature-metabolism-study':['Research review','রিসার্চ রিভিউ','Glucosamine & Alzheimer’s Study','গ্লুকোসামিন ও আলঝেইমার্স গবেষণা','How to read a research paper’s claims carefully.','গবেষণার দাবি সতর্কভাবে পড়ার উপায়।','/blog/glucosamine-alzheimers-nature-metabolism-study/','/blog/glucosamine-alzheimers-nature-metabolism-study-bangla/',B+'glucosamine-alzheimers-social-w750.webp'],
    'what-is-the-pharmaceutical-industry':['Industry','ফার্মা শিল্প','Pharmaceutical Industry in Bangladesh','বাংলাদেশের ফার্মাসিউটিক্যাল শিল্প','How medicines are made and reach patients.','ওষুধ কীভাবে তৈরি হয়ে রোগীর কাছে পৌঁছায়।','/blog/what-is-the-pharmaceutical-industry/','/blog/what-is-the-pharmaceutical-industry-bangla/',B+'pharma-industry/pharmaceutical-industry-in-bangladesh-how-medicines-reach-you-thumbnail-16x9-w750.webp'],
    'drug-absorption-how-medicine-enters-bloodstream':['Pharmacology basics','ফার্মাকোলজি বেসিক','Drug Absorption: How Does Medicine Enter the Bloodstream?','ওষুধের শোষণ: ওষুধ কীভাবে রক্তে প্রবেশ করে?','Follow a medicine from a swallowed tablet to the bloodstream.','ট্যাবলেট থেকে রক্তপ্রবাহে ওষুধের যাত্রা সহজভাবে জানুন।','/blog/drug-absorption-how-medicine-enters-bloodstream/','/blog/drug-absorption-how-medicine-enters-bloodstream-bangla/','/assets/img/blog/drug-absorption/drug-absorption-cover-cinematic.webp?v=5'],
    'how-do-medicines-work-in-the-body':['Pharmacology basics','ফার্মাকোলজি বেসিক','How Do Medicines Work in the Body?','মানবদেহে ওষুধ কীভাবে কাজ করে?','Understand how medicines interact with receptors and other targets.','ওষুধ কীভাবে receptor ও শরীরের অন্যান্য লক্ষ্যবস্তুর সঙ্গে কাজ করে বুঝুন।','/blog/how-do-medicines-work-in-the-body/','/blog/how-do-medicines-work-in-the-body-bangla/','/assets/img/blog/how-medicines-work/how-do-medicines-work-inside-the-human-body-cover-w750.webp'],
    'why-complete-antibiotic-course-antibiotic-resistance':['Medicine safety','ওষুধের নিরাপত্তা','Why Complete an Antibiotic Course?','অ্যান্টিবায়োটিক কোর্স কেন শেষ করবেন?','Finishing the course, resistance, missed doses and leftovers.','কোর্স শেষ করা, রেজিস্ট্যান্স, ডোজ মিস ও বাকি ওষুধ।','/health-tips/why-complete-antibiotic-course-antibiotic-resistance/','/health-tips/why-complete-antibiotic-course-antibiotic-resistance-bangla/','/assets/img/blog/antibiotic-course/why-complete-antibiotic-course-cover-16x9.webp?v=5'],
    'good-manufacturing-practices-gmp-pharmaceutical-quality':['Pharmaceutical industry','ফার্মাসিউটিক্যাল শিল্প','Good Manufacturing Practices (GMP)','গুড ম্যানুফ্যাকচারিং প্র্যাকটিস (GMP)','How a connected quality system protects medicine quality.','সমন্বিত quality system কীভাবে ওষুধের মান রক্ষা করে।','/blog/good-manufacturing-practices-gmp-pharmaceutical-quality/','/blog/good-manufacturing-practices-gmp-pharmaceutical-quality-bangla/',B+'gmp/gmp-good-manufacturing-practices-cover.webp?v=1']
  };
  var R={
    "drug-vs-medicine": [
        "generic-name-vs-brand-name",
        "expiry-date-vs-manufacturing-date-medicine",
        "what-is-the-pharmaceutical-industry"
    ],
    "generic-name-vs-brand-name": [
        "drug-vs-medicine",
        "expiry-date-vs-manufacturing-date-medicine",
        "when-to-take-ppi-before-meals"
    ],
    "expiry-date-vs-manufacturing-date-medicine": [
        "generic-name-vs-brand-name",
        "medicine-stability-testing-how-shelf-life-is-established",
        "drug-vs-medicine"
    ],
    "when-to-take-ppi-before-meals": [
        "heartburn-vs-acid-reflux-vs-gerd",
        "generic-name-vs-brand-name",
        "drug-vs-medicine"
    ],
    "heartburn-vs-acid-reflux-vs-gerd": [
        "when-to-take-ppi-before-meals",
        "drug-vs-medicine",
        "expiry-date-vs-manufacturing-date-medicine"
    ],
    "how-to-take-iron-tablets-properly": [
        "iron-deficiency-vs-anemia",
        "expiry-date-vs-manufacturing-date-medicine",
        "generic-name-vs-brand-name"
    ],
    "iron-deficiency-vs-anemia": [
        "how-to-take-iron-tablets-properly",
        "drug-vs-medicine",
        "glucosamine-alzheimers-nature-metabolism-study"
    ],
    "glucosamine-alzheimers-nature-metabolism-study": [
        "what-is-the-pharmaceutical-industry",
        "drug-vs-medicine",
        "generic-name-vs-brand-name"
    ],
    "what-is-the-pharmaceutical-industry": [
        "drug-vs-medicine",
        "generic-name-vs-brand-name",
        "glucosamine-alzheimers-nature-metabolism-study"
    ],
    "drug-absorption-how-medicine-enters-bloodstream": [
        "drug-distribution-how-medicines-reach-their-target",
        "how-do-medicines-work-in-the-body",
        "drug-vs-medicine"
    ],
    "drug-distribution-how-medicines-reach-their-target": [
        "drug-absorption-how-medicine-enters-bloodstream",
        "how-do-medicines-work-in-the-body",
        "drug-metabolism-how-the-body-processes-medicines"
    ],
    "how-do-medicines-work-in-the-body": [
        "drug-vs-medicine",
        "generic-name-vs-brand-name",
        "when-to-take-ppi-before-meals"
    ],
    "why-complete-antibiotic-course-antibiotic-resistance": [
        "generic-name-vs-brand-name",
        "expiry-date-vs-manufacturing-date-medicine",
        "drug-vs-medicine"
    ],
    "medicine-stability-testing-how-shelf-life-is-established": [
        "expiry-date-vs-manufacturing-date-medicine",
        "good-manufacturing-practices-gmp-pharmaceutical-quality",
        "quality-assurance-vs-quality-control"
    ],
    "good-manufacturing-practices-gmp-pharmaceutical-quality": [
        "what-is-the-pharmaceutical-industry",
        "medicine-stability-testing-how-shelf-life-is-established",
        "how-do-medicines-work-in-the-body"
    ]
};
  var P='/assets/img/products/';
  var PR={
    finix:['Finix','Rabeprazole sodium · Opsonin Pharma','রেবিপ্রাজল সোডিয়াম · অপসোনিন ফার্মা','/brands/finix/',P+'finix-20-capsule-box.webp'],
    mups:['Finix MUPS 20','Rabeprazole · MUPS tablet','রেবিপ্রাজল · MUPS ট্যাবলেট','/brands/finix-mups/',P+'finix-mups-20-tablet-box.webp'],
    hp:['Finix HP','H. pylori therapy pack · prescribed use','এইচ. পাইলোরি থেরাপি প্যাক · প্রেসক্রিপশনে','/brands/finix-hp/',P+'finix-hp-pack-box.webp'],
    malifa:['Malifa 30 mg','Ferric maltol · Navana Pharmaceuticals','ফেরিক মালটল · নাভানা ফার্মাসিউটিক্যালস','/brands/malifa/',P+'malifa-30-capsule-box.webp']
  };
  var PM={
    'when-to-take-ppi-before-meals':['finix','mups','hp'],
    'heartburn-vs-acid-reflux-vs-gerd':['finix','mups','hp'],
    'how-to-take-iron-tablets-properly':['malifa'],
    'iron-deficiency-vs-anemia':['malifa']
  };
  var slug=location.pathname.replace(/\/$/,'').split('/').filter(Boolean).pop()||'';
  slug=slug.replace(/-bangla$/,'');
  var A0=A;
  function rail(track,inner){
    var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
    var pos=1,last=0,hover=false,focus=false,down=false,drag=false,sx=0,sl=0,userAt=-1e9,setAt=0;
    function half(){var g=parseFloat(getComputedStyle(inner).columnGap)||0;return (inner.scrollWidth+g)/2}
    function wrapPos(){var h=half();if(h<=track.clientWidth)return;
      if(track.scrollLeft>=h){track.scrollLeft-=h}else if(track.scrollLeft<1){track.scrollLeft+=h}}
    track.scrollLeft=1;
    track.addEventListener('scroll',function(){
      if(Math.abs(track.scrollLeft-setAt)>2)userAt=performance.now();
      wrapPos();
    },{passive:true});
    track.addEventListener('mouseenter',function(){hover=true});
    track.addEventListener('mouseleave',function(){hover=false});
    track.addEventListener('focusin',function(){focus=true});
    track.addEventListener('focusout',function(){focus=false});
    track.addEventListener('touchstart',function(){down=true;userAt=performance.now()},{passive:true});
    ['touchend','touchcancel'].forEach(function(n){track.addEventListener(n,function(){down=false;userAt=performance.now()},{passive:true})});
    /* mouse / pen: drag to move */
    track.addEventListener('pointerdown',function(e){
      if(e.pointerType==='touch'||e.button!==0)return;
      down=true;drag=false;sx=e.clientX;sl=track.scrollLeft;
    });
    window.addEventListener('pointermove',function(e){
      if(!down||e.pointerType==='touch')return;
      var dx=e.clientX-sx;
      if(!drag&&Math.abs(dx)>5){drag=true;track.classList.add('ae-drag')}
      if(drag){track.scrollLeft=sl-dx;userAt=performance.now();if(track.scrollLeft>=half()-1||track.scrollLeft<1){wrapPos();sx=e.clientX;sl=track.scrollLeft}}
    });
    window.addEventListener('pointerup',function(e){
      if(e.pointerType==='touch')return;
      if(down){down=false;userAt=performance.now();setTimeout(function(){drag=false;track.classList.remove('ae-drag')},0)}
    });
    track.addEventListener('click',function(e){if(drag){e.preventDefault();e.stopPropagation()}},true);
    track.addEventListener('dragstart',function(e){e.preventDefault()});
    if(reduce)return;
    function step(t){
      var dt=last?Math.min(t-last,60):0;last=t;
      var paused=hover||focus||down||document.hidden||(t-userAt<1600);
      if(paused){pos=track.scrollLeft}
      else{pos+=dt*0.03;track.scrollLeft=pos;setAt=track.scrollLeft;
        var h=half();if(h>track.clientWidth&&pos>=h){pos-=h;track.scrollLeft=pos;setAt=track.scrollLeft}}
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function start(LIST){
  var A={},ORDER=[];
  if(LIST&&LIST.length){
    LIST.forEach(function(x){A[x.slug]=[x.tag_en,x.tag_bn,x.title_en,x.title_bn,x.desc_en,x.desc_bn,x.url_en,x.url_bn,x.img,x.img_bn||''];ORDER.push(x.slug)});
  }else{A=A0;ORDER=Object.keys(A0)}
  if(!A[slug]||document.querySelector('.ae-band'))return;
  /* Section 1 "Related articles": up to 5 hand-picked / same-topic / newest articles (static grid).
     Section 2 "Continue with these articles": every other article, moving slowly right to left. */
  /* Health Tips articles only suggest Health Tips; Pharma Blog articles only suggest Pharma Blog. */
  function isHT(k){return A[k]&&A[k][0]==='Health Tips'}
  var HT=isHT(slug);
  ORDER=ORDER.filter(function(k){return isHT(k)===HT});
  var me=A[slug],rel=[];
  function add(k){if(k!==slug&&A[k]&&isHT(k)===HT&&rel.indexOf(k)<0&&rel.length<5)rel.push(k)}
  if(R[slug]&&R[slug].length){R[slug].forEach(add)}
  else{ORDER.forEach(function(k){if(A[k][0]===me[0])add(k)});ORDER.forEach(add)}
  var more=ORDER.filter(function(k){return k!==slug&&k!=='how-do-medicines-work-in-the-body'&&rel.indexOf(k)<0});
  if(more.length<4)more=ORDER.filter(function(k){return k!==slug});
  if(more.length<2)more=ORDER.filter(function(k){return k!==slug});
  var paneBn=document.getElementById('pane-bn');
  var htmlBn=document.documentElement.lang==='bn';
  function isBn(){return paneBn?!paneBn.hidden:htmlBn}
  /* remove the old static related block(s) */
  Array.prototype.forEach.call(document.querySelectorAll('main .related'),function(n){n.remove()});
  function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.textContent=h;return e}
  var band=el('section','ae-band');
  band.setAttribute('aria-labelledby','ae-title');
  var wrap=el('div','ae-wrap');band.appendChild(wrap);
  var head=el('div','ae-head');
  var eyebrow=el('p','ae-eyebrow');
  var h2=el('h2','ae-title');h2.id='ae-title';
  head.append(eyebrow,h2);
  var all=el('a','ae-all');all.href=HT?'/health-tips/':'/blog/';
  head.appendChild(all);
  var cards=[];
  function card(k,box,clone){
    var a=A[k];
    var c=el('a','ae-card');
    if(clone){c.setAttribute('aria-hidden','true');c.tabIndex=-1}
    var fig=el('span','ae-fig');
    var im=el('img');im.src=a[8];im.loading='lazy';im.decoding='async';im.width=750;im.height=422;im.alt=a[2];im.draggable=false;im.addEventListener('error',function(){if(!im.dataset.fallbackTried){im.dataset.fallbackTried='1';im.src=im.src.replace(/-w750(?=\\.(?:webp|jpg)$)/,'');}}, {once:true});
    fig.appendChild(im);
    var tag=el('small'),t=el('strong'),d=el('em'),go=el('b','ae-go');
    var body=el('span','ae-body');body.append(tag,t,d,go);
    c.append(fig,body);box.appendChild(c);
    cards.push({k:k,a:a,c:c,im:im,tag:tag,t:t,d:d,go:go});
  }
  var grid=el('div','ae-grid ae-n'+rel.length);
  rel.forEach(function(k){card(k,grid)});
  var head2=el('div','ae-head ae-head2');
  var eyebrow2=el('p','ae-eyebrow'),h2b=el('h2','ae-title ae-title2');h2b.id='ae-title2';
  head2.append(eyebrow2,h2b);
  /* "Continue with these articles": a rail that drifts right to left and can be dragged or swiped by hand. */
  var track=el('div','ae-rail');
  track.setAttribute('aria-labelledby','ae-title2');
  var inner=el('div','ae-rail-in');track.appendChild(inner);
  more.forEach(function(k){card(k,inner)});
  track.setAttribute('tabindex','0');
  track.setAttribute('role','region');
  track.setAttribute('aria-label','More articles. Drag or swipe to browse.');
  wrap.append(head,grid,head2,track);

  /* the plain-HTML link list is for search engines and no-JS readers; the band replaces it */
  Array.prototype.forEach.call(document.querySelectorAll('.more-articles'),function(n){n.hidden=true});
  var prods=(PM[slug]||[]).map(function(k){return PR[k]});
  var pbox=el('div','ae-prod');
  var ph=el('div','ae-prod-head'),pt=el('h3'),pn=el('p');
  ph.append(pt,pn);
  var pg=el('div','ae-prod-grid');
  var pcards=prods.map(function(p){
    var c=el('a','ae-pc');c.href=p[3];
    var im=el('img');im.src=p[4];im.alt='';im.loading='lazy';im.width=120;im.height=120;
    var s=el('span'),n=el('strong',null,p[0]),g=el('em'),go=el('b');
    s.append(n,g,go);c.append(im,s);pg.appendChild(c);
    return {p:p,im:im,g:g,go:go,c:c};
  });
  if(!prods.length){
    var c=el('a','ae-pc ae-pc-wide');c.href='/portfolio/';
    var s=el('span'),n=el('strong'),g=el('em'),go=el('b');
    s.append(n,g,go);c.appendChild(s);pg.appendChild(c);
    pcards=[{generic:true,n:n,g:g,go:go}];
  }
  pbox.append(ph,pg);wrap.appendChild(pbox);
  var note=el('p','ae-note');wrap.appendChild(note);
  function render(){
    var bn=isBn();
    band.lang=bn?'bn':'en';
    eyebrow.textContent=bn?'একই বিষয়ে':'ON THE SAME TOPIC';
    h2.textContent=bn?'সম্পর্কিত আর্টিকেল':'Related articles';
    eyebrow2.textContent=bn?'পরবর্তী পাঠ':'KEEP LEARNING';
    h2b.textContent=bn?'এবার এগুলোও পড়ুন':'Continue with these articles';
    all.textContent=HT?(bn?'সব স্বাস্থ্য টিপস ↗':'All health tips ↗'):(bn?'সব আর্টিকেল ↗':'All articles ↗');
    cards.forEach(function(x){
      var a=x.a;
      x.c.hidden=!!(bn&&(!a[7]||a[7]===a[6]));
      x.c.href=bn?(a[7]||"#"):a[6];
      x.im.alt=bn?a[3]:a[2];
      var src=(bn&&a[9])?a[9]:a[8];if(x.im.getAttribute('src')!==src)x.im.src=src;
      x.tag.textContent=bn?a[1]:a[0];
      x.t.textContent=bn?a[3]:a[2];
      x.d.textContent=bn?a[5]:a[4];
      x.go.textContent=bn?'পড়ুন →':'Read article →';
    });
    pt.textContent=bn?'সম্পর্কিত প্রোডাক্ট তথ্য':'Related product information';
    pn.textContent=bn?'পোর্টফোলিও থেকে — শুধু রেফারেন্সের জন্য':'From my portfolio — for reference only';
    pcards.forEach(function(x){
      if(x.generic){
        x.n.textContent=bn?'আমার পোর্টফোলিও দেখুন':'Explore my portfolio';
        x.g.textContent=bn?'ওষুধ ও প্রোডাক্ট সম্পর্কিত তথ্যপাতা':'Medicine and product information pages';
        x.go.textContent=bn?'পোর্টফোলিও →':'Portfolio →';
      }else{
        x.g.textContent=bn?x.p[2]:x.p[1];
        x.go.textContent=bn?'প্রোডাক্ট তথ্য →':'Product information →';
      }
    });
    note.textContent=bn
      ?'প্রোডাক্ট পাতাগুলো স্বাস্থ্যসেবা পেশাজীবী ও আগ্রহী পাঠকের জন্য সাধারণ তথ্য। ওষুধ নিজে থেকে শুরু বা বন্ধ করবেন না — চিকিৎসক বা ফার্মাসিস্টের পরামর্শ নিন।'
      :'Product pages are general information for professionals and interested readers. Do not start or stop a medicine on your own; ask your doctor or pharmacist.';
  }
  render();
  Array.prototype.slice.call(inner.children).forEach(function(node){
    var clone=node.cloneNode(true);clone.setAttribute('aria-hidden','true');clone.tabIndex=-1;
    clone.querySelectorAll('a,button,[tabindex]').forEach(function(el){el.tabIndex=-1});
    inner.appendChild(clone);
  });
  rail(track,inner);
  var foot=document.querySelector('body > footer');if(foot)document.body.insertBefore(band,foot);else document.body.appendChild(band);
  if(paneBn&&window.MutationObserver){
    new MutationObserver(render).observe(paneBn,{attributes:true,attributeFilter:['hidden']});
  }
  }
  if(window.fetch){
    fetch('/assets/articles.json?v='+V+'-'+new Date().toISOString().slice(0,10)).then(function(r){return r.ok?r.json():null})
      .then(function(j){start(j)},function(){start(null)});
  }else start(null);
})();
