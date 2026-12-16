const {PurgeCSS}=require('purgecss');const fs=require('fs');
(async()=>{const r=await new PurgeCSS().purge({content:['index.html','assets/*.js','assets/home-motion.css'],css:['assets/style.css'],keyframes:true,fontFace:true,variables:true,safelist:{standard:[/^is-/,/^has-/,/^js/,/^no-js/,/open/,/active/,/scrolled/,/visible/,/show/,/hide/,/hidden/,/lang/,/^nav/,/^site-/,/^reveal/,/^in-view/,/^ready/,/^loaded/,/^dark/,/^light/],deep:[],greedy:[]}});
fs.writeFileSync('assets/style.home.css',r[0].css);console.log(fs.statSync('assets/style.css').size,'->',r[0].css.length)})();
