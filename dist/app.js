const products = [
  ['Lithium battery packs','动力锂电池包','Vehicle power with in-house battery management.','搭载自主研发的电池管理系统。','lithium-cutout.webp','battery.html'],
  ['Fast chargers','高频快速充电机','Onboard and stationary chargers from DC 24 V to 800 V.','覆盖 DC24V 至 DC800V，支持车载与放置型。','charger-cutout.webp','chargers.html'],
  ['Energy storage','储能系统','Second-life batteries and off-grid power applications.','面向动力电池梯次利用与离网供电。','storage-cutout.webp','EnergyStorage.html'],
  ['Battery technology','新一代电池技术','Sodium-ion cells, semi-solid batteries and liquid cooling.','钠离子、半固态电池与液冷电池技术。','technology-cutout.webp','NewTechnology.html']
];
const grid = document.querySelector('#productGrid');
if (grid) grid.innerHTML = products.map(([name,zh,copy,translation,img,link],index) => `<a class="product" href="${link}"><div class="product-heading"><h3 data-zh="${zh}">${name}</h3><span class="product-number" aria-hidden="true">${String(index+1).padStart(2,"0")}</span></div><div class="product-visual"><img class="product-illustration" loading="lazy" alt="" src="assets/illustration-${["lithium","charger","storage","technology"][index]}.svg"><img class="product-photo" loading="lazy" alt="" src="assets/${img}"></div><div class="product-copy"><p data-zh="${translation}">${copy}</p></div></a>`).join('');
const bilingual = [...document.querySelectorAll('[data-zh]')];
bilingual.forEach(el => el.dataset.en = el.innerHTML);
const lang = document.querySelector('#lang');
let currentLanguage = 'en';
function translated(zh, en) {
  return currentLanguage === 'zh' ? zh : translations[zh]?.[currentLanguage] || en;
}
function setLanguage(value) {
  currentLanguage = ['en','zh','ja','es'].includes(value) ? value : 'en';
  document.documentElement.lang = currentLanguage === 'zh' ? 'zh-CN' : currentLanguage;
  lang.value = currentLanguage;
  document.querySelector('#languageLabel').textContent = {en:'English',zh:'中文',ja:'日本語',es:'Español'}[currentLanguage];
  document.querySelectorAll('[data-language]').forEach(option => option.setAttribute('aria-checked', String(option.dataset.language === currentLanguage)));
  bilingual.forEach(el => { el.innerHTML = currentLanguage === "zh" ? el.dataset.zh : translated(el.dataset.copyKey || el.dataset.zh, el.dataset.en); });
  try { localStorage.setItem('hirano-language', currentLanguage); } catch {}
  const labels = {
    en: ['Search products','Toggle navigation','Language'],
    zh: ['搜索产品','展开导航','语言'],
    ja: ['製品を検索','ナビゲーションを開く','言語'],
    es: ['Buscar productos','Abrir navegación','Idioma']
  }[currentLanguage];
  document.querySelector('#searchToggle').setAttribute('aria-label', labels[0]);
  document.querySelector('#menu').setAttribute('aria-label', labels[1]);
  lang.setAttribute('aria-label', labels[2]);
  const title = document.querySelector('.interior h1') || document.querySelector('.hero-stage h1');
  if (title) document.title = title.textContent.trim().replace(/\s+/g,' ') + ' | Hirano';
  renderResults();
  languageDropdown.refresh(currentLanguage);
  document.dispatchEvent(new Event('hirano:languagechange'));
}
const languageDropdown = new SiteDropdown({
 root: document.querySelector('.language-control'),
 trigger: lang, panel: document.querySelector('#languageMenu'),
 options: document.querySelectorAll('[data-language]'),
 label: document.querySelector('#languageLabel'), value: 'en',
 onSelect: setLanguage
});
siteDropdowns.push(languageDropdown);
function closeLanguage(returnFocus = false) { languageDropdown.close(returnFocus); }
const nav = document.querySelector('#nav');
const menu = document.querySelector('#menu');
function toggleMenu(open) {
  nav.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
}
menu.onclick = () => toggleMenu(!nav.classList.contains('open'));
nav.onclick = () => toggleMenu(false);
document.addEventListener('keydown', event => {
  if(event.key === 'Escape' && nav.classList.contains('open')) { toggleMenu(false); menu.focus(); }
});


const searchPanel = document.querySelector('#searchPanel');
const searchToggle = document.querySelector('#searchToggle');
const searchInput = document.querySelector('#search');
const results = document.querySelector('#results');
function renderResults() {
  const chinese = document.documentElement.lang === 'zh-CN';
  const query = searchInput.value.trim().toLowerCase();
  results.replaceChildren();
  for (const [en, zh, description, translation, , page] of products) {
    if (![en, zh, description, translation, translated(zh,en), translated(translation,description)].join(' ').toLowerCase().includes(query)) continue;
    const link = document.createElement('a');
    link.href = page;
    link.textContent = translated(zh, en) + '';
    results.append(link);
  }
  if (!results.children.length) results.textContent = ({zh:'未找到相关产品',ja:'該当する製品が見つかりません',es:'No se encontraron productos'})[currentLanguage] || 'No matching products';
}
function setSearch(open) {
  searchPanel.hidden = !open;
  searchToggle.setAttribute('aria-expanded', String(open));
  document.body.classList.toggle('search-open',open);
  document.querySelectorAll('body > main, body > section, body > footer, header > .head').forEach(el => el.inert = open);
  if (open) { closeLanguage(); toggleMenu(false); renderResults(); searchInput.focus(); }
  else searchToggle.focus();
}
searchToggle.onclick = () => setSearch(searchPanel.hidden);
searchInput.oninput = renderResults;
document.querySelector('#searchClose').onclick = () => setSearch(false);
searchPanel.addEventListener('keydown', event => {
  if (event.key !== 'Tab') return;
  const focusable = [...searchPanel.querySelectorAll('button,input,a[href]')];
  const first = focusable[0], last = focusable[focusable.length-1];
  if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
  else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
});
menu.onclick = () => { setSearch(false); toggleMenu(!nav.classList.contains('open')); };
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !searchPanel.hidden) { setSearch(false); searchToggle.focus(); }
});
document.addEventListener('click', event => {
  if (!searchPanel.hidden && !event.target.closest('header')) setSearch(false);
});

const track = document.querySelector('.brand-track');
if (track) {
const repeatedLogos = track.firstElementChild.cloneNode(true);
repeatedLogos.setAttribute('aria-hidden', 'true');
repeatedLogos.querySelectorAll('a').forEach(link => link.tabIndex = -1);
track.append(repeatedLogos);
}
try { setLanguage(localStorage.getItem('hirano-language') || 'en'); } catch { setLanguage('en'); }
const enquiryForm = document.querySelector('#enquiryForm');
if (enquiryForm) enquiryForm.addEventListener('submit', event => {
  event.preventDefault();
  if (!enquiryForm.reportValidity()) return;
  const data = new FormData(enquiryForm);
  const subject = 'Website enquiry: ' + data.get('product');
  const body = 'Name: ' + data.get('name') + '\nCompany: ' + data.get('company') + '\nEmail: ' + data.get('email') + '\nProduct: ' + data.get('product') + '\n\n' + data.get('message');
  location.href = 'mailto:hirano@hirano.com.cn?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  document.querySelector('#enquiryStatus').textContent = ({zh:'请在邮件应用中发送您的咨询。如草稿未打开，请直接发邮件至 hirano@hirano.com.cn。',ja:'メールアプリから送信してください。下書きが開かない場合は hirano@hirano.com.cn へ直接ご連絡ください。',es:'Envíe su consulta desde su aplicación de correo. Si no se abre el borrador, escriba a hirano@hirano.com.cn.'})[currentLanguage] || 'Send your enquiry in your email app. If no draft opens, email hirano@hirano.com.cn directly.';
});
const copyMessages = {
 en: ['Copy contact detail','Copied','Copy failed — select the text to copy'],
 zh: ['复制联系方式','已复制','复制失败，请选中文字复制'],
 ja: ['連絡先をコピー','コピーしました','テキストを選択してコピーしてください'],
 es: ['Copiar datos de contacto','Copiado','Seleccione el texto para copiarlo']
};
function updateCopyLabels() {
  document.querySelectorAll('.copy-contact').forEach(button => {
    button.setAttribute('aria-label',copyMessages[currentLanguage][0]);
    button.querySelector('.copy-feedback').textContent = '';
  });
  document.querySelectorAll('.map-pin').forEach(pin => pin.setAttribute('aria-label',pin.querySelector('.pin-label').textContent));
}
document.addEventListener('hirano:languagechange', updateCopyLabels);
updateCopyLabels();
document.querySelectorAll('.copy-contact').forEach(button => {
 button.addEventListener('click', async () => {
  const text = button.parentElement.querySelector('.copy-value').innerText.trim();
  let success = false;
  try { await navigator.clipboard.writeText(text); success = true; } catch {
    const area = document.createElement('textarea');
    area.value = text; area.style.position='fixed';area.style.opacity='0';
    document.body.append(area);area.select();
    try { success = document.execCommand('copy'); } catch {}
    area.remove();button.focus();
  }
  const status = button.querySelector('.copy-feedback');
  status.textContent = copyMessages[currentLanguage][success ? 1 : 2];
  clearTimeout(button.copyTimeout);
  button.copyTimeout = setTimeout(() => status.textContent='',2400);
 });
});
document.querySelectorAll('.applications details').forEach(details => {
 const summary = details.querySelector('summary');
 summary.addEventListener('click', event => {
  if (details.open || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  event.preventDefault();
  const from = details.getBoundingClientRect().height;
  details.open = true;
  const to = details.getBoundingClientRect().height;
  details.style.overflow = 'hidden';
  const animation = details.animate([{height:from+'px'},{height:to+'px'}],{duration:300,easing:'cubic-bezier(.22,1,.36,1)'});
  const clean = () => details.style.removeProperty('overflow');
  animation.onfinish = clean;animation.oncancel = clean;
 });
});
document.querySelectorAll('[data-technical-diagram]').forEach(diagram => {
 const buttons=[...diagram.querySelectorAll('[data-select-part]')];
 function select(part) {
  buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.selectPart === part)));
  diagram.querySelectorAll('[data-part]').forEach(layer => layer.dataset.selected = String(layer.dataset.part === part));
  diagram.querySelectorAll('[data-explain-part]').forEach(copy => copy.hidden = copy.dataset.explainPart !== part);
 }
 buttons.forEach(button => {
  button.addEventListener('click',()=>select(button.dataset.selectPart));
  button.addEventListener('focus',()=>select(button.dataset.selectPart));
  button.addEventListener('pointerenter',event=>{if(event.pointerType==='mouse')select(button.dataset.selectPart)});
 });
 select(buttons[0].dataset.selectPart);
});

const interestRoot = document.querySelector('.product-dropdown');
if (interestRoot) {
 const input = document.querySelector('#productInterest');
 const requestedProduct = {battery:'Industrial batteries',chargers:'Fast chargers',EnergyStorage:'Energy storage',NewTechnology:'Other'}[new URLSearchParams(location.search).get('product')];
 if (requestedProduct) input.value = requestedProduct;
 const interestDropdown = new SiteDropdown({
  root: interestRoot, trigger: document.querySelector('#productInterestTrigger'),
  panel: document.querySelector('#productInterestMenu'),
  options: interestRoot.querySelectorAll('[data-value]'),
  label: document.querySelector('#productInterestLabel'),value:input.value,
  onSelect: value => { input.value = value; }
 });
 siteDropdowns.push(interestDropdown);
 document.addEventListener('hirano:languagechange',()=>interestDropdown.refresh());
 document.querySelector('#enquiryForm').addEventListener('reset',()=>{
  requestAnimationFrame(()=>{input.value='Industrial batteries';interestDropdown.refresh(input.value);});
 });
}
const productCursorMedia = matchMedia('(hover: hover) and (pointer: fine)');
const productCursor = document.createElement('span');
productCursor.className = 'product-view-cursor';
productCursor.setAttribute('aria-hidden','true');
document.body.append(productCursor);
function updateProductCursorText() {
 productCursor.textContent = {en:'View more',zh:'了解更多',ja:'詳しく見る',es:'Ver más'}[currentLanguage];
}
updateProductCursorText();
document.addEventListener('hirano:languagechange',updateProductCursorText);
function hideProductCursor() { productCursor.dataset.visible = 'false'; }
document.querySelectorAll('.products .product').forEach(card => {
 card.addEventListener('pointermove', event => {
  if (!productCursorMedia.matches || event.pointerType !== 'mouse') return;
  productCursor.style.left = event.clientX + 'px';
  productCursor.style.top = event.clientY + 'px';
  productCursor.dataset.visible = 'true';
 });
 card.addEventListener('pointerleave',hideProductCursor);
 card.addEventListener('pointercancel',hideProductCursor);
 card.addEventListener('click',hideProductCursor);
});
addEventListener('blur',hideProductCursor);
addEventListener('scroll',hideProductCursor,{passive:true});
productCursorMedia.addEventListener('change',hideProductCursor);

// One shared underline moves between the active links during page navigation.
function mountNavIndicator() {
 const primaryNav = document.querySelector('header #nav');
 if (!primaryNav) return;
 primaryNav.querySelectorAll('.nav-active-indicator').forEach(marker => marker.remove());
 const activeLink = primaryNav.querySelector('a[aria-current="page"]');
 if (!activeLink) return;
 const marker = document.createElement('span');
 marker.className = 'nav-active-indicator';
 marker.setAttribute('aria-hidden', 'true');
 activeLink.append(marker);
 primaryNav.classList.add('has-nav-indicator');
}
mountNavIndicator();
document.addEventListener('hirano:languagechange', mountNavIndicator);
