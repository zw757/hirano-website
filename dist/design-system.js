(() => {
 const toast=document.querySelector('#ds-toast');let toastTimer;
 function announce(text){clearTimeout(toastTimer);toast.textContent=text;toast.classList.add('is-visible');toastTimer=setTimeout(()=>toast.classList.remove('is-visible'),2600);}
 document.querySelectorAll('[data-copy]').forEach(button=>button.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(button.dataset.copy);announce(`Copied ${button.dataset.copy}`);}
  catch{announce(`Color value: ${button.dataset.copy}`);}
 }));
 document.querySelectorAll('[data-demo]').forEach(button=>button.addEventListener('click',()=>announce(button.dataset.demo+' · design system demo')));
 const dropdown=new SiteDropdown({root:document.querySelector('#ds-dropdown'),trigger:document.querySelector('#ds-dropdown-trigger'),panel:document.querySelector('#ds-dropdown-menu'),options:document.querySelectorAll('#ds-dropdown-menu button'),label:document.querySelector('#ds-dropdown-label'),value:'0'});
 siteDropdowns.push(dropdown);
 document.querySelector('#ds-form').addEventListener('submit',event=>{event.preventDefault();announce('Enquiry preview ready. No message was sent.');});
 const tabs=[...document.querySelectorAll('.ds-tabs [role=tab]')],panel=document.querySelector('#ds-tab-content');
 function selectTab(tab){tabs.forEach(item=>{item.setAttribute('aria-selected',String(item===tab));item.tabIndex=item===tab?0:-1;});panel.setAttribute('aria-labelledby',tab.id);panel.textContent=tab.textContent+' selected.';}
 tabs.forEach((tab,i)=>{tab.addEventListener('click',()=>selectTab(tab));tab.addEventListener('keydown',event=>{let index;if(event.key==='ArrowRight')index=(i+1)%tabs.length;else if(event.key==='ArrowLeft')index=(i-1+tabs.length)%tabs.length;else if(event.key==='Home')index=0;else if(event.key==='End')index=tabs.length-1;else return;event.preventDefault();selectTab(tabs[index]);tabs[index].focus();});});
 const replay=document.querySelector('#ds-motion-replay');
 replay.addEventListener('click',()=>{replay.classList.remove('is-playing');requestAnimationFrame(()=>requestAnimationFrame(()=>replay.classList.add('is-playing')));});
 const links=[...document.querySelectorAll('.ds-nav a')],sections=links.map(link=>document.querySelector(link.hash));
 let scheduled=false;
 function updateSection(){scheduled=false;let current=sections[0];const threshold=innerWidth<=800?180:140;for(const section of sections){if(section.getBoundingClientRect().top<=threshold)current=section;}links.forEach(link=>{if(link.hash==='#'+current.id)link.setAttribute('aria-current','location');else link.removeAttribute('aria-current');});}
 addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(updateSection);}},{passive:true});addEventListener('resize',updateSection);updateSection();
})();
