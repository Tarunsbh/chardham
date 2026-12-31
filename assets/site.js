(function(){var C=window.CONFIG;
function wa(m){return 'https://wa.me/'+C.whatsapp+'?text='+encodeURIComponent(m)}
function mail(s,b){return 'mailto:'+C.email+'?subject='+encodeURIComponent(s)+'&body='+encodeURIComponent(b)}
document.querySelectorAll('[data-wa]').forEach(function(a){var m=a.dataset.wa;if(a.dataset.url)m+='\nPage: '+location.href;a.href=wa(m)});
document.querySelectorAll('[data-mail]').forEach(function(a){if(!C.email){a.remove();return}a.hidden=false;a.style.display='';if(a.tagName==='A'){a.href=mail(a.dataset.mail,'Namaste! '+a.dataset.mail+'\nPage: '+location.href);if(a.dataset.show)a.textContent='Email '+C.email}});
document.querySelectorAll('[data-tel]').forEach(function(a){if(C.phone)a.href='tel:'+C.phone;else a.remove()});
var x=document.getElementById('extra');if(x){[['address','Address'],['hours','Support hours'],['instagram','Instagram'],['facebook','Facebook'],['youtube','YouTube']].forEach(function(k){var v=C[k[0]];if(!v)return;var p=document.createElement('p');p.textContent=k[1]+': ';if(/^https:/.test(v)){var a=document.createElement('a');a.href=v;a.textContent=v;p.appendChild(a)}else p.textContent+=v;x.appendChild(p)})}
document.querySelectorAll('form.planner').forEach(function(f){
 var d=f.querySelector('[type=date]');if(d)d.min=new Date().toLocaleDateString('en-CA');
 f.addEventListener('submit',function(e){e.preventDefault();
  var get=function(k){return +((f.elements[k]||{}).value||0)};
  var n=get('Total travellers'),s=get('Adults')+get('Children')+get('Senior citizens'),st=f.querySelector('.status');
  if(s&&s!==n){st.textContent='Adults + children + senior citizens should equal total travellers. Count seniors separately from adults.';return}
  var lines=['Namaste, I am interested in planning my Char Dham Yatra.',''];new FormData(f).forEach(function(v,k){if(String(v).trim())lines.push(k+': '+v)});
  lines.push('','Please share the itinerary and quotation.');var body=lines.join('\n');
  if(e.submitter&&e.submitter.value==='mail'){location.href=mail('Yatra enquiry: '+f.elements['Yatra'].value,body);st.textContent='Your email app should open with the message filled in. It is not sent until you press Send there.'}
  else{window.open(wa(body),'_blank')||(location.href=wa(body));st.textContent='WhatsApp is opening. Press Send there to deliver your enquiry.'}})})})();
(function(){var h=document.querySelector('header');function f(){h.classList.toggle('solid',scrollY>24)}addEventListener('scroll',f,{passive:true});f()})();
document.querySelectorAll('.chips button').forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;document.querySelectorAll('.chips button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});document.querySelectorAll('.pk').forEach(function(c){c.hidden=!!f&&c.dataset.c.split(' ').indexOf(f)<0})})});
(function(){var h=location.hash.slice(1),b=h&&document.querySelector('.chips [data-f="'+h+'"]');if(b)b.click()})();
(function(){var f=document.getElementById('finder');if(!f)return;var d=JSON.parse(document.getElementById('fdata').textContent),c=f.elements.city,t=f.elements.trip,root=(document.querySelector('.brand').getAttribute('href')||'').replace(/index\.html$/,'');
function trips(){var k=t.value;t.innerHTML='';Object.keys(d[c.value]).forEach(function(x){t.add(new Option(x,x))});if(d[c.value][k])t.value=k;show()}
function show(){var r=d[c.value][t.value];f.querySelector('.fres').textContent=c.value+' to '+t.value+': '+r[1]+' (typical)';f.querySelector('.fview').href=root+r[0]+'/index.html';f.querySelector('.fwa').href='https://wa.me/919555009712?text='+encodeURIComponent('Namaste! Please quote: '+c.value+' to '+t.value+' Yatra, '+f.elements.tier.value+' stay, '+f.elements.n.value+' traveller(s).')}
c.addEventListener('change',trips);f.addEventListener('input',show);f.addEventListener('submit',function(e){e.preventDefault()});trips()})();
document.querySelectorAll('.dd>button').forEach(function(b){b.addEventListener('click',function(){var o=b.parentNode.classList.toggle('open');b.setAttribute('aria-expanded',o)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){document.getElementById('mt').checked=false;document.querySelectorAll('.dd.open').forEach(function(d){d.classList.remove('open')})}});
(function(){if(!window.IntersectionObserver||matchMedia('(prefers-reduced-motion:reduce)').matches)return;var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('section>.wrap').forEach(function(w){if(w.getBoundingClientRect().top>innerHeight){w.classList.add('rv');o.observe(w)}});document.body.classList.add('js')})();
