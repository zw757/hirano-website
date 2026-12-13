/* Shared dark dropdown for navigation controls and form fields. */
class SiteDropdown {
 constructor({root,trigger,panel,options,label,value,onSelect}) {
  Object.assign(this,{root,trigger,panel,options:[...options],label,value,onSelect});
  this.options.forEach(option=>option.addEventListener('click',()=>{
   this.value=this.optionValue(option);
   this.refresh();
   onSelect?.(this.value);
   this.close(true);
  }));
  trigger.addEventListener('click',()=>panel.hidden ? this.open() : this.close(true));
  trigger.addEventListener('keydown',event=>{
   if(['ArrowDown','ArrowUp'].includes(event.key)){event.preventDefault();this.open();}
  });
  panel.addEventListener('keydown',event=>{
   const i=this.options.indexOf(document.activeElement);
   let next;
   if(event.key==='ArrowDown')next=(i+1)%this.options.length;
   else if(event.key==='ArrowUp')next=(i-1+this.options.length)%this.options.length;
   else if(event.key==='Home')next=0;
   else if(event.key==='End')next=this.options.length-1;
   else if(event.key==='Escape'){event.preventDefault();event.stopPropagation();this.close(true);return;}
   else if(event.key==='Tab'){this.trigger.focus();this.close();return;}
   else return;
   event.preventDefault();this.options[next].focus();
  });
  // Dismiss before the next control's click, without cancelling its tap.
  document.addEventListener('pointerdown',event=>{if(!root.contains(event.target))this.close();});
  // Safari can blur a button with no relatedTarget during a touch.
  // Keep the panel mounted until the option receives its click.
  root.addEventListener('focusout',event=>{if(event.relatedTarget && !root.contains(event.relatedTarget))this.close();});
  this.refresh();
 }
 optionValue(option){return option.dataset.value ?? option.dataset.language;}
 refresh(value=this.value) {
  this.value=value;
  this.options.forEach(option=>option.setAttribute('aria-checked',String(this.optionValue(option)===value)));
  const selected=this.options.find(option=>this.optionValue(option)===value);
  if(selected && this.label)this.label.textContent=selected.firstElementChild.textContent;
 }
 open(){
  document.dispatchEvent(new CustomEvent('dropdown:open',{detail:this}));
  this.panel.hidden=false;this.trigger.setAttribute('aria-expanded','true');
  (this.options.find(option=>this.optionValue(option)===this.value)||this.options[0]).focus();
 }
 close(focus=false){this.panel.hidden=true;this.trigger.setAttribute('aria-expanded','false');if(focus)this.trigger.focus();}
}
const siteDropdowns=[];
document.addEventListener('dropdown:open',event=>siteDropdowns.forEach(dropdown=>{if(dropdown!==event.detail)dropdown.close();}));
