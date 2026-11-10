(() => {
 const tabs=[...document.querySelectorAll('[data-recruitment-tab]')];
 if(!tabs.length)return;
 function activate(key,focus=false){
  tabs.forEach(tab=>{const active=tab.dataset.recruitmentTab===key;tab.setAttribute('aria-selected',String(active));tab.tabIndex=active?0:-1;document.getElementById(tab.getAttribute('aria-controls')).hidden=!active;if(active&&focus)tab.focus();});
 }
 tabs.forEach((tab,i)=>{
  tab.addEventListener('click',()=>activate(tab.dataset.recruitmentTab));
  tab.addEventListener('keydown',e=>{let next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;if(e.key==='ArrowLeft')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();activate(tabs[next].dataset.recruitmentTab,true);}});
 });
 function fromHash(){const key=location.hash==='#social-recruitment'?'social':'campus';activate(key);if(/recruitment/.test(location.hash))document.getElementById('opportunities').scrollIntoView();}
 document.querySelectorAll('a[href="#campus-recruitment"]').forEach(a=>a.addEventListener('click',()=>activate('campus')));
 addEventListener('hashchange',fromHash);fromHash();
})();
// Use the displayed recruiting contact for every application draft.
(() => {
 const contact=document.querySelector('.recruitment-contact a[href^="mailto:"]');
 if(!contact)return;
 const recipient=contact.getAttribute('href').slice(7).split('?')[0];
 function updateApplications(){
  const lang=document.documentElement.lang;
  const prefix=lang.startsWith('zh')?'应聘':lang==='ja'?'応募':lang==='es'?'Solicitud':'Application';
  document.querySelectorAll('.recruitment-job').forEach(job=>{
   const title=job.querySelector('.recruitment-role').textContent.trim();
   job.querySelector('.company-cta').href='mailto:'+recipient+'?subject='+encodeURIComponent(prefix+' — '+title);
  });
 }
 document.addEventListener('hirano:languagechange',updateApplications);updateApplications();
})();
