const products = [
  ['Lithium battery packs','动力锂电池包','Vehicle power with in-house battery management.','搭载自主研发的电池管理系统。','KMC115-SH302C182-NKA-01.png','battery.html'],
  ['Fast chargers','高频快速充电机','Onboard and stationary chargers from DC 24 V to 800 V.','覆盖 DC24V 至 DC800V，支持车载与放置型。','cdj.png','chargers.html'],
  ['Energy storage','储能系统','Second-life batteries and off-grid power applications.','面向动力电池梯次利用与离网供电。','es.png','EnergyStorage.html'],
  ['Battery technology','新一代电池技术','Sodium-ion cells, semi-solid batteries and liquid cooling.','钠离子、半固态电池与液冷电池技术。','Na-A3-48160H116-PNN-01G.png','NewTechnology.html']
];
const grid = document.querySelector('#productGrid');
grid.innerHTML = products.map(([name,zh,copy,translation,img,link]) => `<a class="product" href="http://www.hirano.com.cn/${link}"><img loading="lazy" alt="" src="assets/${img}"><h3 data-zh="${zh}">${name}</h3><p data-zh="${translation}">${copy}</p><span data-zh="查看详情 ↗">View details ↗</span></a>`).join('');
const bilingual = [...document.querySelectorAll('[data-zh]')];
bilingual.forEach(el => el.dataset.en = el.innerHTML);
const lang = document.querySelector('#lang');
lang.onclick = () => {
  const chinese = document.documentElement.lang === 'en';
  document.documentElement.lang = chinese ? 'zh-CN' : 'en';
  bilingual.forEach(el => el.innerHTML = chinese ? el.dataset.zh : el.dataset.en);
  lang.innerHTML = chinese ? '中文 <span>/ EN</span>' : 'EN <span>/ 中文</span>';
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
const sections = ['top','company','products','applications','contact'];
function markSection() {
  let current = 'top';
  for (const id of sections.slice(1)) {
    if (document.getElementById(id).getBoundingClientRect().top <= innerHeight * .35) current = id;
  }
  nav.querySelectorAll('a').forEach(link => link.classList.toggle('active',link.hash === '#' + current));
}
addEventListener('scroll',markSection,{passive:true});
markSection();
