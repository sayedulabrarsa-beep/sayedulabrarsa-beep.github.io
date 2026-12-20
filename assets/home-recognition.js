/* Homepage "Celebrate progress": gentle photo slideshow. Pauses on hover/focus, stops after a click, static for reduced motion. */
(function(){
  var box=document.querySelector('.ed-recognition-photo');
  if(!box)return;
  var imgs=[].slice.call(box.querySelectorAll('img'));
  if(imgs.length<2)return;
  box.classList.add('ed-rp-js');
  var cur=0,timer=null,stopped=false;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dots=document.createElement('div');dots.className='ed-rp-dots';
  var btns=imgs.map(function(_,i){
    var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show photo '+(i+1)+' of '+imgs.length);
    b.addEventListener('click',function(){stopped=true;go(i)});dots.appendChild(b);return b;
  });
  box.appendChild(dots);
  function go(n){
    cur=(n+imgs.length)%imgs.length;
    imgs.forEach(function(im,i){im.classList.toggle('is-on',i===cur);if(i===cur)im.loading='eager'});
    btns.forEach(function(b,i){if(i===cur)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
  }
  function tick(){if(!stopped&&!document.hidden)go(cur+1)}
  function start(){if(reduce||stopped||timer)return;timer=setInterval(tick,5200)}
  function pause(){if(timer){clearInterval(timer);timer=null}}
  box.addEventListener('mouseenter',pause);box.addEventListener('mouseleave',start);
  box.addEventListener('focusin',pause);box.addEventListener('focusout',start);
  if('IntersectionObserver' in window){
    new IntersectionObserver(function(e){e[0].isIntersecting?start():pause()},{threshold:.25}).observe(box);
  }else start();
  go(0);
})();
