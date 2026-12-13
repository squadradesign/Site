(function(){
 var f=document.getElementById('filters');
 if(f){var e=document.getElementById('empty'),p=document.getElementById('projects');
  f.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
   f.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');
   var k=b.dataset.f,n=0;p.querySelectorAll('[data-cat]').forEach(function(c){var s=(k==='all'||c.dataset.cat===k);c.style.display=s?'':'none';if(s)n++});
   e.style.display=n?'none':'';});
  e.style.display=p.children.length?'none':'';}
 var form=document.getElementById('form');
 if(form){form.addEventListener('submit',function(ev){
  if(form.action.indexOf('__unset__')>-1){ev.preventDefault();document.getElementById('ok').style.display='block';document.getElementById('ok').textContent='Form not connected yet. Please message us on WhatsApp.';return;}
  ev.preventDefault();fetch(form.action,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}}).then(function(r){return r.json().catch(function(){return {}}).then(function(j){
   var o=document.getElementById('ok');o.style.display='block';
   if(r.ok&&String(j.success)==='true'){o.textContent="Thank you! We'll reply soon.";form.reset();}
   else{o.textContent=(j&&j.message)?j.message:'Something went wrong. Please message us on WhatsApp.';}
  })}).catch(function(){var o=document.getElementById('ok');o.style.display='block';o.textContent='Something went wrong. Please message us on WhatsApp.';});});}
})();
/* scroll-driven active word (Framer ScrollWords) */
(function(){
 var blocks=document.querySelectorAll('[data-scrollwords]');if(!blocks.length)return;
 function upd(){var vh=window.innerHeight;blocks.forEach(function(b){
  var li=b.querySelectorAll('li'),c=b.querySelector('.count'),r=b.getBoundingClientRect();
  var p=(vh*0.75-r.top)/(r.height+vh*0.25);p=Math.max(0,Math.min(.999,p));
  var i=Math.floor(p*li.length);li.forEach(function(x,k){x.classList.toggle('act',k===i)});
  if(c)c.textContent=('0'+(i+1)).slice(-2);});}
 window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
})();
