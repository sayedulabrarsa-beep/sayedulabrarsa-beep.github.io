(function(){
  if(!window.HTMLDialogElement)return;
  var d=document.createElement('dialog');d.id='cert-view';
  d.innerHTML='<button type="button">Close ✕</button><img alt="">';
  document.body.appendChild(d);
  var img=d.querySelector('img');
  d.addEventListener('click',function(e){if(e.target!==img)d.close();});
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a.cert-link');
    if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;
    e.preventDefault();img.src=a.href;img.alt=a.getAttribute('data-cert');d.setAttribute('aria-label',img.alt);d.showModal();
  });
})();
