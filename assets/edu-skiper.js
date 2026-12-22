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
    cards.forEach(function(c,i){c.style.setProperty('--i',i)});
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

  /* ---------- Showcases (cards left, details right) ---------- */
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
  var OPEN={'/learning/':'See it on the Learning page','#professional':'See the certificates below','/publications/':'See it on Publications','/community/':'See it in Community','/about/':'About me'};

  function modelTile(li,kick){
    var a=li.querySelector('a:not(.cert-link)');if(!a)return null;
    var img=a.querySelector('img');
    var m={logos:img?[img]:[],title:txt(a.querySelector('b')),count:'',kick:kick};
    var pane=el('div','edu-pane');
    pane.appendChild(el('p','edu-kick',kick));
    var h=el('h3');h.textContent=m.title;pane.appendChild(h);
    var d=el('p');d.textContent=txt(a.querySelector('span'));pane.appendChild(d);
    var href=a.getAttribute('href');
    if(href){var o=el('a','edu-open');o.href=href;o.textContent=(OPEN[href]||'Read more')+(href.charAt(0)==='#'?' ↓':' →');pane.appendChild(o)}
    var cert=li.querySelector('a.cert-link');if(cert)pane.appendChild(cert.cloneNode(true));
    m.pane=pane;return m;
  }
  function modelCard(li,kick){
    var logos=[].slice.call(li.querySelectorAll('img.rf-uni-logo'));
    var title=txt(li.querySelector(':scope > b'));
    var ul=li.querySelector(':scope > ul');
    var n=ul?ul.children.length:0;
    var m={logos:logos,title:title,count:n?(n+(n===1?' certificate':' certificates')):'',kick:kick};
    var pane=el('div','edu-pane');
    pane.appendChild(el('p','edu-kick',kick));
    var h=el('h3');h.textContent=title;pane.appendChild(h);
    if(ul)pane.appendChild(ul.cloneNode(true));
    var sk=li.querySelector(':scope > .rf-skills');if(sk)pane.appendChild(sk.cloneNode(true));
    [].forEach.call(li.querySelectorAll(':scope > a.cert-link'),function(a){pane.appendChild(a.cloneNode(true))});
    m.pane=pane;return m;
  }
  function build(cfg){
    var sec=document.getElementById(cfg.id);if(!sec)return;
    var wrap=sec.querySelector('.wrap');if(!wrap)return;
    var kick=txt(wrap.querySelector('.eyebrow'))||'';
    var items=[].slice.call(wrap.querySelectorAll(cfg.items));
    var models=items.map(function(li){return cfg.tile?modelTile(li,kick):modelCard(li,kick)}).filter(Boolean);
    if(models.length<2)return;

    var show=el('div','edu-show edu-show--'+cfg.type);
    var stage=el('div','edu-stage');
    var sw=el('div','swiper');var wr=el('div','swiper-wrapper');sw.appendChild(wr);
    models.forEach(function(m,i){
      var s=el('div','swiper-slide');var f=el('div','edu-face');
      var lg=el('div','edu-logos');m.logos.forEach(function(im){lg.appendChild(eagerClone(im))});f.appendChild(lg);
      var b=el('b');b.textContent=m.title;f.appendChild(b);
      if(m.count){var sm=el('small');sm.textContent=m.count;f.appendChild(sm)}
      s.appendChild(f);wr.appendChild(s);
    });
    stage.appendChild(sw);
    var ctl=el('div','edu-ctl');
    var prev=el('button',null,ARROW.l);prev.type='button';prev.setAttribute('aria-label','Previous');
    var next=el('button',null,ARROW.r);next.type='button';next.setAttribute('aria-label','Next');
    var count=el('span','edu-count');count.setAttribute('aria-live','polite');
    ctl.appendChild(prev);ctl.appendChild(count);ctl.appendChild(next);stage.appendChild(ctl);

    var detail=el('div','edu-detail');
    models.forEach(function(m,i){m.pane.hidden=i!==0;detail.appendChild(m.pane)});
    show.appendChild(stage);show.appendChild(detail);
    wrap.appendChild(show);sec.classList.add('edu-on');var cr=wrap.querySelector('.edu-credit');if(cr)wrap.appendChild(cr);

    function setPane(i){
      models.forEach(function(m,k){m.pane.hidden=k!==i});
      count.textContent=(i+1<10?'0':'')+(i+1)+' / '+(models.length<10?'0':'')+models.length;
    }
    var opts=Object.assign({speed:reduce?0:600,loop:models.length>=6,watchSlidesProgress:true,keyboard:{enabled:true,onlyInViewport:true}},EFFECTS[cfg.type]);
    if(cfg.type==='cards')delete opts.slideToClickedSlide;
    var sp=new Swiper(sw,opts);
    sp.on('slideChange',function(){setPane(sp.realIndex)});
    prev.addEventListener('click',function(){sp.slidePrev()});
    next.addEventListener('click',function(){sp.slideNext()});
    setPane(0);
    show._swiper=sp;
  }
  [{id:'learned',type:'coverflow',items:'ul.rf-tiles > li',tile:true},
   {id:'universities',type:'clip',items:'ul.rf-uni > li.rf-uni-card'},
   {id:'professional',type:'cards',items:'ul.rf-uni > li.rf-uni-card'},
   {id:'workshops',type:'creative',items:'ul.rf-uni > li.rf-uni-card'}].forEach(build);
})();
