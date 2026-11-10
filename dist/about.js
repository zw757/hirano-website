// One continuous roadmap, using native scrolling for touch and trackpads.
(() => {
 const rail=document.querySelector('.history-scroll');
 if(!rail)return;
 const items=[...rail.querySelectorAll('.history-milestones>li')];
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const moveTo=index=>rail.scrollTo({left:items[index].offsetLeft-items[0].offsetLeft,behavior:reduced.matches?'instant':'smooth'});
 items.forEach((item,index)=>item.querySelector('button').addEventListener('click',()=>moveTo(index)));
 let frame=0;
 const update=()=>{
  frame=0;
  const first=items[0].offsetLeft;
  const nearest=items.reduce((best,item,i)=>Math.abs(item.offsetLeft-first-rail.scrollLeft)<Math.abs(items[best].offsetLeft-first-rail.scrollLeft)?i:best,0);
  items.forEach((item,i)=>{
   const button=item.querySelector('button');
   if(i===nearest)button.setAttribute('aria-current','step');
   else button.removeAttribute('aria-current');
  });
 };
 rail.addEventListener('scroll',()=>{if(!frame)frame=requestAnimationFrame(update);},{passive:true});
 rail.addEventListener('keydown',event=>{
  if(event.target!==rail)return;
  const width=items[0].getBoundingClientRect().width;
  if(event.key==='ArrowRight'||event.key==='ArrowLeft'){
   event.preventDefault();rail.scrollBy({left:width*(event.key==='ArrowRight'?1:-1),behavior:reduced.matches?'instant':'smooth'});
  }else if(event.key==='Home'||event.key==='End'){
   event.preventDefault();moveTo(event.key==='Home'?0:items.length-1);
  }
 });
 // Mouse users can drag the open rail without changing touch scrolling.
 let drag;
 rail.addEventListener('pointerdown',event=>{
  if(event.pointerType!=='mouse'||event.button!==0||event.target.closest('button'))return;
  drag={x:event.clientX,left:rail.scrollLeft};
  rail.setPointerCapture(event.pointerId);rail.classList.add('is-dragging');
 });
 rail.addEventListener('pointermove',event=>{if(drag)rail.scrollLeft=drag.left+drag.x-event.clientX;});
 const stop=()=>{drag=null;rail.classList.remove('is-dragging');};
 rail.addEventListener('pointerup',stop);rail.addEventListener('pointercancel',stop);rail.addEventListener('lostpointercapture',stop);
})();
