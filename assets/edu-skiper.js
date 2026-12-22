/* Education page showcases. Layouts inspired by Skiper UI (https://skiper-ui.com): Skiper 34 stacking cards, 48 cards, 49 coverflow, 50 creative, 54 focus clip.
   Rebuilt in plain JavaScript with Swiper (MIT, /assets/lib). All text, logos and certificate links come from the page's own markup. */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ARROW={l:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
             r:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'};
  function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e}
  function txt(n){return n?n.textContent.replace(/\s+/g,' ').trim():''}
  function eagerClone(img){var c=img.cloneNode(true);c.removeAttribute('loading');c.removeAttribute('class');c.removeAttribute('width');c.removeAttribute('height');c.setAttribute('decoding','async');return c}

  /* ---------- Education & Academic Journey: stacking cards ---------- */
  (function(){
    var stack=document.querySelector('.band .stack');if(!stack)return;
    var cards=[].slice.call(stack.querySelectorAll('.entry'));if(cards.length<2)return;
    document.body.classList.add('edu-stack-on');
    cards.forEach(function(c,i){
      c.style.setProperty('--i',i);
      var h=txt(c.querySelector('h2')),lvl=/bachelor/i.test(h)?"University · Bachelor's":/higher secondary/i.test(h)?'College level':/secondary school/i.test(h)?'School · Secondary':/^jsc/i.test(h)?'School · Junior':'';
      if(lvl){var pill=el('span','edu-lvl');pill.textContent=lvl;c.appendChild(pill)}
      c.appendChild(el('span','edu-wm','<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M32 12 4 26l28 14 28-14-28-14Z"/><path d="M14 33v13c0 4 8 8 18 8s18-4 18-8V33"/><path d="M60 26v16"/></svg>'));
      c.appendChild(el('span','edu-bar'));
    });
    if(reduce)return;
    var tick=false;
    function update(){
      tick=false;
      cards.forEach(function(c,i){
        var next=cards[i+1];
        if(!next){c.style.transform='';c.style.filter='';return}
        var h=c.offsetHeight||1;
        var stuck=parseFloat(getComputedStyle(c).top)||0;
        var gap=next.getBoundingClientRect().top-stuck;       /* how far the next card still is */
        var p=Math.max(0,Math.min(1,1-gap/(h*1.05)));
        var s=1-.13*p,r=(i%2?1:-1)*2.4*p;
        c.style.transform=p>0?'scale('+s.toFixed(4)+') rotate('+r.toFixed(3)+'deg)':'';
        c.style.filter=p>0?'brightness('+(1-.32*p).toFixed(3)+')':'';
      });
    }
    function req(){if(!tick){tick=true;requestAnimationFrame(update)}}
    addEventListener('scroll',req,{passive:true});addEventListener('resize',req);update();
  })();

  /* ---------- Showcases: swipe / drag / scroll sideways, short caption + link to the details page ---------- */
  if(!window.Swiper)return;
  var EFFECTS={
    coverflow:{effect:'coverflow',slidesPerView:'auto',centeredSlides:true,grabCursor:true,slideToClickedSlide:true,
      coverflowEffect:{rotate:40,stretch:0,depth:100,modifier:1,slideShadows:true}},
    clip:{slidesPerView:'auto',centeredSlides:true,grabCursor:true,spaceBetween:18,slideToClickedSlide:true},
    cards:{effect:'cards',grabCursor:true,cardsEffect:{perSlideOffset:9,perSlideRotate:3,slideShadows:true}},
    creative:{effect:'creative',slidesPerView:'auto',centeredSlides:true,grabCursor:true,slideToClickedSlide:true,
      creativeEffect:{prev:{shadow:true,origin:'left center',translate:['-5%',0,-200],rotate:[0,100,0]},
                      next:{origin:'right center',translate:['5%',0,-200],rotate:[0,-100,0]}}}
  };
  function detailsHref(li,tileHref){
    if(tileHref)return tileHref.charAt(0)==='#'?'/education/details/'+tileHref:tileHref;
    var id=li.getAttribute('data-did');return id?'/education/details/#'+id:'/education/details/';
  }
  function modelTile(li,kick){
    var a=li.querySelector('a:not(.cert-link)');if(!a)return null;
    var img=a.querySelector('img');
    return {logos:img?[img]:[],title:txt(a.querySelector('b')),meta:txt(a.querySelector('span')),kick:'Beyond the classroom',href:detailsHref(li,a.getAttribute('href'))};
  }
  function modelCard(li,kick){
    var ul=li.querySelector(':scope > ul');var n=ul?ul.children.length:0;
    var items=ul?[].slice.call(ul.children).map(function(c){
      var k=c.cloneNode(true),em=k.querySelector('em'),a=c.querySelector('a');
      var date=em&&!em.querySelector('a')?txt(em):'';
      [].forEach.call(k.querySelectorAll('em,a'),function(x){x.remove()});
      return {t:txt(k),d:date,href:a?a.getAttribute('href'):''};
    }).filter(function(x){return x.t}):[];
    var courses=items.map(function(x){return x.t});
    return {logos:[].slice.call(li.querySelectorAll('img.rf-uni-logo')),title:txt(li.querySelector(':scope > b')),
      meta:n?(n+(n===1?' certificate':' certificates')):'',kick:kick,href:detailsHref(li),courses:courses,items:items};
  }
  function build(cfg){
    var sec=document.getElementById(cfg.id);if(!sec)return;
    var wrap=sec.querySelector('.wrap');if(!wrap)return;
    var kick=txt(wrap.querySelector('.eyebrow'))||'';
    if(cfg.premium){var ps=wrap.querySelectorAll('.rf-sub');if(ps[1])ps[1].classList.add('edu-note')}
    var items=[].slice.call(wrap.querySelectorAll(cfg.items));
    var models=items.map(function(li){return cfg.tile?modelTile(li,kick):modelCard(li,kick)}).filter(Boolean);
    if(models.length<2)return;

    var show=el('div','edu-show edu-show--'+cfg.type);
    var stage=el('div','edu-stage');
    var sw=el('div','swiper');var wr=el('div','swiper-wrapper');sw.appendChild(wr);
    models.forEach(function(m){
      var s=el('div','swiper-slide');var f=el('div','edu-face');
      var lg=el('div','edu-logos');m.logos.forEach(function(im){lg.appendChild(eagerClone(im))});f.appendChild(lg);
      s.appendChild(f);wr.appendChild(s);
    });
    var pg=el('div','swiper-pagination');
    sw.appendChild(pg);stage.appendChild(sw);

    /* short caption under the cards (title, one line, link to the details page) */
    var cap=el('div',cfg.split?'edu-side':'edu-cap');cap.setAttribute('aria-live','polite');
    if(cfg.split)show.classList.add('edu-show--split');
    if(cfg.flat){var row=el('div','edu-flat-in');row.appendChild(stage);row.appendChild(cap);show.appendChild(row);show.classList.add('edu-show--flat')}
    else{show.appendChild(stage);show.appendChild(cap)}
    if(cfg.premium){show.classList.add('edu-show--premium');sec.classList.add('edu-prem')}
    wrap.appendChild(show);sec.classList.add('edu-on');
    var cr=wrap.querySelector('.edu-credit');if(cr)wrap.appendChild(cr);

    function setCap(i){
      var m=models[i];cap.classList.remove('edu-cap-in');
      cap.innerHTML='';
      var top=el('div','edu-cap-top');var pill=el('span','edu-pill');pill.textContent=m.kick;var t=el('strong');t.textContent=m.title;
      top.appendChild(pill);top.appendChild(t);cap.appendChild(top);
      if(cfg.split&&m.items&&m.items.length){
        var ul=el('ul','edu-mini');var max=cfg.max||3;
        m.items.slice(0,max).forEach(function(it){
          var li=el('li');var t=el('span','t');t.textContent=it.t;li.appendChild(t);
          if(it.d){var d=el('small','d');d.textContent=it.d;li.appendChild(d)}
          if(it.href){var c=el('a','cert-link edu-cert');c.href=it.href;c.setAttribute('data-cert',it.t);c.textContent='Certificate ↗';li.appendChild(c)}
          ul.appendChild(li)});
        if(m.items.length>max){var more=el('li','edu-mini-more');more.textContent='+ '+(m.items.length-max)+' more';ul.appendChild(more)}
        cap.appendChild(ul);
      }
      var bot=el('div','edu-cap-bot');
      if(m.meta){var sm=el('small');sm.textContent=m.meta;bot.appendChild(sm)}
      var a=el('a','edu-more');a.href=m.href;a.textContent='View details →';bot.appendChild(a);cap.appendChild(bot);
      void cap.offsetWidth;cap.classList.add('edu-cap-in');
    }
    var opts=Object.assign({speed:reduce?0:600,loop:models.length>=6,keyboard:{enabled:true,onlyInViewport:true},
      mousewheel:{forceToAxis:true,releaseOnEdges:true,sensitivity:1},threshold:6,touchStartPreventDefault:false,
      pagination:cfg.type==='cards'?false:{el:pg,clickable:true,dynamicBullets:true,dynamicMainBullets:5}},EFFECTS[cfg.type]);
    if(cfg.type==='cards')delete opts.slideToClickedSlide;
    var sp=new Swiper(sw,opts);
    sp.on('slideChange',function(){setCap(sp.realIndex)});
    setCap(0);
    show._swiper=sp;
  }
  [{id:'learned',type:'coverflow',items:'ul.rf-tiles > li',tile:true},
   {id:'universities',type:'clip',items:'ul.rf-uni > li.rf-uni-card'},
   {id:'professional',type:'cards',items:'ul.rf-uni > li.rf-uni-card',split:true,premium:true,max:3},
   {id:'workshops',type:'creative',items:'ul.rf-uni > li.rf-uni-card',split:true,flat:true,max:3}].forEach(build);
})();
