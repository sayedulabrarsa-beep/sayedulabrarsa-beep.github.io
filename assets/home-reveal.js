/* Photo grid: each photo flies in from depth (rotate, move, fade) as it scrolls into view. Scroll-linked, so it also plays backwards. */
(function(){
  var grid=document.getElementById('edw');if(!grid)return;
  var items=[].slice.call(grid.querySelectorAll('.edw-item'));if(!items.length)return;
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  /* fixed "random" values, so every visit looks the same */
  var seed=7;function rnd(){seed=(seed*16807)%2147483647;return(seed-1)/2147483646}
  function between(a,b){return a+(b-a)*rnd()}
  var st=items.map(function(){return{rx:between(-38,38),ry:between(-48,48),rz:between(-9,9),tx:between(-90,90),ty:between(120,260),tz:between(-420,-160)}});
  grid.classList.add('edw-js');
  var tick=false;
  function ease(t){return 1-Math.pow(1-t,3)}
  function update(){
    tick=false;var vh=window.innerHeight||800;
    var cols=getComputedStyle(grid).gridTemplateColumns.split(' ').length||1;
    var gtop=grid.getBoundingClientRect().top;
    items.forEach(function(it,i){
      var r={top:gtop+it.offsetTop,bottom:gtop+it.offsetTop+it.offsetHeight};
      if(r.bottom<-200||r.top>vh+200){var far=r.top>vh+200;if(far){var q=st[i];it.style.opacity=0;it.style.transform='translate3d('+q.tx+'px,'+q.ty+'px,'+q.tz+'px) rotateX('+q.rx+'deg) rotateY('+q.ry+'deg) rotateZ('+q.rz+'deg)'}return}
      var lag=(i%cols)*.035;
      var p=Math.max(0,Math.min(1,(vh*.97-r.top)/(vh*.5)-lag));
      var e=ease(p),k=1-e,q=st[i];
      it.style.opacity=Math.min(1,p*1.6).toFixed(3);
      it.style.transform=p>=1?'':'translate3d('+(q.tx*k).toFixed(1)+'px,'+(q.ty*k).toFixed(1)+'px,'+(q.tz*k).toFixed(1)+'px) rotateX('+(q.rx*k).toFixed(2)+'deg) rotateY('+(q.ry*k).toFixed(2)+'deg) rotateZ('+(q.rz*k).toFixed(2)+'deg)';
    });
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(update)}}
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);update();
})();
