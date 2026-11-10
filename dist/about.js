// Keep the history concise: four milestones are visible in each period.
const historyTabs=[...document.querySelectorAll('.history-tabs [role="tab"]')];
function selectHistoryTab(tab){
 historyTabs.forEach(item=>{
  const selected=item===tab;
  item.setAttribute('aria-selected',String(selected));
  item.tabIndex=selected?0:-1;
  document.getElementById(item.getAttribute('aria-controls')).hidden=!selected;
 });
}
historyTabs.forEach((tab,index)=>{
 tab.addEventListener('click',()=>selectHistoryTab(tab));
 tab.addEventListener('keydown',event=>{
  let next;
  if(event.key==='ArrowRight')next=(index+1)%historyTabs.length;
  else if(event.key==='ArrowLeft')next=(index+historyTabs.length-1)%historyTabs.length;
  else if(event.key==='Home')next=0;
  else if(event.key==='End')next=historyTabs.length-1;
  else return;
  event.preventDefault();selectHistoryTab(historyTabs[next]);historyTabs[next].focus();
 });
});
