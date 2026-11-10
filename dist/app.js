const products = [
  ['Lithium battery packs','动力锂电池包','Vehicle power with in-house battery management.','搭载自主研发的电池管理系统。','lithium.webp','battery.html'],
  ['Fast chargers','高频快速充电机','Onboard and stationary chargers from DC 24 V to 800 V.','覆盖 DC24V 至 DC800V，支持车载与放置型。','charger.webp','chargers.html'],
  ['Energy storage','储能系统','Second-life batteries and off-grid power applications.','面向动力电池梯次利用与离网供电。','es.png','EnergyStorage.html'],
  ['Battery technology','新一代电池技术','Sodium-ion cells, semi-solid batteries and liquid cooling.','钠离子、半固态电池与液冷电池技术。','technology.webp','NewTechnology.html']
];
const grid = document.querySelector('#productGrid');
if (grid) grid.innerHTML = products.map(([name,zh,copy,translation,img,link]) => `<a class="product" href="http://www.hirano.com.cn/${link}"><div class="product-visual"><img loading="lazy" alt="" src="assets/${img}"></div><div class="product-copy"><h3 data-zh="${zh}">${name}</h3><p data-zh="${translation}">${copy}</p><i class="product-arrow" aria-hidden="true">↗</i></div></a>`).join('');
const bilingual = [...document.querySelectorAll('[data-zh]')];
bilingual.forEach(el => el.dataset.en = el.innerHTML);
const lang = document.querySelector('#lang');
lang.onclick = () => {
  const chinese = document.documentElement.lang === 'en';
  try { localStorage.setItem('hirano-language',chinese ? 'zh' : 'en'); } catch {}
  document.documentElement.lang = chinese ? 'zh-CN' : 'en';
  bilingual.forEach(el => el.innerHTML = chinese ? el.dataset.zh : el.dataset.en);
  renderResults();
  lang.setAttribute('aria-label', chinese ? 'Switch to English' : 'Switch to Chinese');
};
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
    if (![en, zh, description, translation].join(' ').toLowerCase().includes(query)) continue;
    const link = document.createElement('a');
    link.href = 'http://www.hirano.com.cn/' + page;
    link.textContent = (chinese ? zh : en) + ' ↗';
    results.append(link);
  }
  if (!results.children.length) results.textContent = chinese ? '未找到相关产品' : 'No matching products';
}
function setSearch(open) {
  searchPanel.hidden = !open;
  searchToggle.setAttribute('aria-expanded', String(open));
  if (open) { toggleMenu(false); renderResults(); searchInput.focus(); }
}
searchToggle.onclick = () => setSearch(searchPanel.hidden);
searchInput.oninput = renderResults;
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
track.append(repeatedLogos);
}
try { if(localStorage.getItem('hirano-language')==='zh') lang.click(); } catch {}
const enquiryForm = document.querySelector('#enquiryForm');
if (enquiryForm) enquiryForm.addEventListener('submit', event => {
  event.preventDefault();
  if (!enquiryForm.reportValidity()) return;
  const data = new FormData(enquiryForm);
  const subject = 'Website enquiry: ' + data.get('product');
  const body = 'Name: ' + data.get('name') + '\nCompany: ' + data.get('company') + '\nEmail: ' + data.get('email') + '\nProduct: ' + data.get('product') + '\n\n' + data.get('message');
  location.href = 'mailto:hirano@hirano.com.cn?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  document.querySelector('#enquiryStatus').textContent = document.documentElement.lang === 'zh-CN' ? '请在邮件应用中发送您的咨询。如草稿未打开，请直接发邮件至 hirano@hirano.com.cn。' : 'Send your enquiry in your email app. If no draft opens, email hirano@hirano.com.cn directly.';
});
