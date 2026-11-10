(() => {
 const gallery=document.querySelector('.careers-gallery');
 const control=document.querySelector('.gallery-motion');
 if(!gallery||!control)return;
 const originals=[...gallery.querySelectorAll('img')];
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let paused=false,hovered=false,focused=false,visible=false,frame=0,last=0,period=0,position=0,clones=[],holdUntil=0;
 const language=()=>document.documentElement.lang.startsWith('zh')?'zh':document.documentElement.lang;
 function label(){
  const words={en:['Pause slideshow','Play slideshow'],zh:['暂停轮播','播放轮播'],ja:['スライドを一時停止','スライドを再生'],es:['Pausar presentación','Reproducir presentación']}[language()] || ['Pause slideshow','Play slideshow'];
  control.textContent=words[Number(paused)];control.setAttribute('aria-pressed',String(paused));
  control.hidden=reduced.matches;
 }
 function measure(){
  const shouldLoop=!reduced.matches;
  if(shouldLoop&&!clones.length){
   clones=originals.map(img=>{const copy=img.cloneNode(true);copy.alt='';copy.setAttribute('aria-hidden','true');copy.loading='eager';gallery.append(copy);return copy;});
  }else if(!shouldLoop&&clones.length){clones.forEach(img=>img.remove());clones=[];}
  period=clones.length?clones[0].offsetLeft-originals[0].offsetLeft:0;
  gallery.classList.toggle('gallery-loop',shouldLoop);
  label();sync();
 }
 function tick(now){
  frame=0;
  const elapsed=last?Math.min(now-last,50):0;last=now;
  if(now>=holdUntil&&period>0){
   position+=elapsed*.032;
   if(position>=period)position-=period;
   gallery.scrollLeft=position;
  }else position=gallery.scrollLeft;
  frame=requestAnimationFrame(tick);
 }
 function sync(){
  const running=!reduced.matches&&!paused&&!hovered&&!focused&&visible&&!document.hidden;
  if(running&&!frame){last=0;position=gallery.scrollLeft;frame=requestAnimationFrame(tick);}
  if(!running&&frame){cancelAnimationFrame(frame);frame=0;last=0;}
 }
 gallery.addEventListener('pointerenter',event=>{if(event.pointerType==='mouse'){hovered=true;sync();}});
 gallery.addEventListener('pointerleave',()=>{hovered=false;sync();});
 gallery.addEventListener('focusin',()=>{focused=true;sync();});
 gallery.addEventListener('focusout',event=>{focused=gallery.contains(event.relatedTarget);sync();});
 gallery.addEventListener('pointerdown',()=>{holdUntil=performance.now()+6000;});
 gallery.addEventListener('wheel',()=>{holdUntil=performance.now()+6000;},{passive:true});
 gallery.addEventListener('keydown',event=>{
  if(event.key!=='ArrowLeft'&&event.key!=='ArrowRight')return;
  event.preventDefault();gallery.scrollBy({left:(event.key==='ArrowRight'?1:-1)*(originals[0].getBoundingClientRect().width+20),behavior:reduced.matches?'instant':'smooth'});
 });
 control.addEventListener('click',()=>{paused=!paused;label();sync();});
 document.addEventListener('visibilitychange',sync);
 document.addEventListener('hirano:languagechange',label);
 reduced.addEventListener('change',measure);
 new ResizeObserver(measure).observe(gallery);
 new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();},{threshold:.05}).observe(gallery);
 measure();
})();
