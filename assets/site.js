(function(){
 var $=function(i){return document.getElementById(i)},m=$('menu'),n=$('nav');
 m.onclick=function(){m.setAttribute('aria-expanded',n.classList.toggle('open'))};
 n.querySelectorAll('a').forEach(function(a){a.onclick=function(){n.classList.remove('open');m.setAttribute('aria-expanded',false)}});
 var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));
 function pick(t,f){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on});if(f)t.focus()}
 tabs.forEach(function(t,i){t.onclick=function(){pick(t)};t.onkeydown=function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){pick(tabs[(i+d+tabs.length)%tabs.length],true);e.preventDefault()}}});
 var figs=document.querySelectorAll('[data-fig]');
 if(figs.length&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(!es.some(function(e){return e.isIntersecting}))return;io.disconnect();var s=document.createElement('script');s.src='/assets/figures.js?v=5';document.body.appendChild(s)},{rootMargin:'200px'});figs.forEach(function(f){io.observe(f)})}
 var form=$('cform');if(!form)return;
 function v(id){return $(id).value.trim()}
 function collect(){var d={n:v('fname'),b:v('fbiz'),p:v('fphone'),j:v('fproj'),m:v('fmsg')},e=$('ferr');
  if(!d.n||!d.j||!d.m){e.textContent='Please add your name, what you are interested in, and what you need.';return null}e.textContent='';return d}
 function body(d){return 'Assalam-o-Alaikum WSNex,\n\nName: '+d.n+(d.b?'\nBusiness: '+d.b:'')+(d.p?'\nPhone: '+d.p:'')+'\nInterested in: '+d.j+'\n\n'+d.m}
 $('sendWa').onclick=function(){var d=collect();if(d)window.open('https://wa.me/923396258977?text='+encodeURIComponent(body(d)),'_blank')};
 if($('sendMail'))$('sendMail').onclick=function(){var d=collect();if(d)location.href='mailto:'+form.dataset.mail+'?subject='+encodeURIComponent('WSNex enquiry: '+d.j)+'&body='+encodeURIComponent(body(d))};
})();
