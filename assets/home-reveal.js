/* Photo grid: each photo unfolds from depth (flip, move, fade) as it scrolls into view. Scroll-linked, so it plays backwards too. */
(function(){
  var grid=document.getElementById('edw');if(!grid)return;
  var items=[].slice.call(grid.querySelectorAll('.edw-item'));if(!items.length)return;
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  /* fixed "random" values, so every visit looks the same */
  var seed=11;function rnd(){seed=(seed*16807)%2147483647;return(seed-1)/2147483646}
  function between(a,b){return a+(b-a)*rnd()}
  var small=window.matchMedia&&window.matchMedia('(max-width:700px)').matches;
  var st=items.map(function(it,i){
    var sgn=rnd()<.5?-1:1;
    it.style.transformOrigin=rnd()<.5?'50% 100%':'50% 0%';
    return{rx:sgn*between(small?40:58,small?70:88),ry:between(-18,18),rz:between(-5,5),tx:between(-40,40),ty:between(90,230),tz:between(-300,-80),d:between(0,.14)};
  });
  var tick=false;
  function ease(t){return 1-Math.pow(1-t,3)}
  function update(){
    tick=false;var vh=window.innerHeight||800;
    var cols=getComputedStyle(grid).gridTemplateColumns.split(' ').length||1,mid=(cols-1)/2;
    var gtop=grid.getBoundingClientRect().top;
    items.forEach(function(it,i){
      var top=gtop+it.offsetTop-(parseFloat(getComputedStyle(it).marginTop)||0);
      var q=st[i];
      var lag=Math.abs((i%cols)-mid)*.05+q.d;      /* centre first, edges later */
      var p=Math.max(0,Math.min(1,(vh*.98-top)/(vh*.6)-lag));
      var e=ease(p),k=1-e;
      it.style.opacity=Math.min(1,p*3).toFixed(3);
      it.style.transform=p>=1?'':'translate3d('+(q.tx*k).toFixed(1)+'px,'+(q.ty*k).toFixed(1)+'px,'+(q.tz*k).toFixed(1)+'px) rotateX('+(q.rx*k).toFixed(2)+'deg) rotateY('+(q.ry*k).toFixed(2)+'deg) rotateZ('+(q.rz*k).toFixed(2)+'deg)';
    });
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(update)}}
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);update();
})();
