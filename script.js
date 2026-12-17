(function(){
 var f=document.getElementById('filters');
 if(f){var e=document.getElementById('empty'),p=document.getElementById('projects');
  f.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
   f.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');
   var k=b.dataset.f,n=0;p.querySelectorAll('[data-cat]').forEach(function(c){var s=(k==='all'||c.dataset.cat===k);c.style.display=s?'':'none';if(s)n++});
   e.style.display=n?'none':'';});
  e.style.display=p.children.length?'none':'';}
 var form=document.getElementById('form');
 if(form){
  var ok=document.getElementById('ok'),pt=(document.documentElement.lang||'').indexOf('pt')===0;
  if(/[?&]sent=1/.test(location.search)){ok.style.display='block';ok.textContent=pt?'Obrigada! Responderemos em breve.':"Thank you! We'll reply soon.";}
  form.addEventListener('submit',function(){
   var n=form.querySelector('[name=_next]');if(n)n.value=location.origin+location.pathname+'?sent=1';
   var bt=form.querySelector('button[type=submit]');if(bt){bt.disabled=true;bt.firstChild.textContent=pt?'Enviando… ':'Sending… ';}
  });
 }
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
/* Home badge: spread the text evenly around the whole ring, in every browser */
(function(){
 var ts=document.querySelectorAll('.spin svg.ring text');if(!ts.length)return;
 function fit(){ts.forEach(function(t){
  var p=document.getElementById('rp'),C=p&&p.getTotalLength?p.getTotalLength():2*Math.PI*50;
  t.setAttribute('letter-spacing','0');
  var len=t.getComputedTextLength(),n=t.textContent.length;
  if(len>0&&n>0)t.setAttribute('letter-spacing',((C-len)/n).toFixed(3));
 });}
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);else window.addEventListener('load',fit);
})();
document.querySelectorAll('.proj-btn[href="#"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));
// whole project card opens the project (the button stays the keyboard/link target)
document.querySelectorAll('.proj').forEach(c=>{const a=c.querySelector('.proj-btn');if(!a||a.getAttribute('href')==='#')return;
 c.classList.add('linked');
 c.addEventListener('click',e=>{if(e.target.closest('a'))return;
  if(e.metaKey||e.ctrlKey)window.open(a.href,'_blank');else location.href=a.href;});
 c.addEventListener('auxclick',e=>{if(e.button===1&&!e.target.closest('a'))window.open(a.href,'_blank');});});
