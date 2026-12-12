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
  if(form.action.indexOf('YOUR_FORM_ID')>-1){ev.preventDefault();document.getElementById('ok').style.display='block';document.getElementById('ok').textContent='Form not connected yet. Please message us on WhatsApp.';return;}
  ev.preventDefault();fetch(form.action,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}}).then(function(r){
   var o=document.getElementById('ok');o.style.display='block';if(r.ok){o.textContent="Thank you! We'll reply soon.";form.reset();}else{o.textContent='Something went wrong. Please message us on WhatsApp.';}
  }).catch(function(){var o=document.getElementById('ok');o.style.display='block';o.textContent='Something went wrong. Please message us on WhatsApp.';});});}
})();
