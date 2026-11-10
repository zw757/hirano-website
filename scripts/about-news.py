"""Verified public news; dates are source publication/document dates."""
from pathlib import Path
import json,re,html
R=Path('dist');data=json.loads((R/'translations.js').read_text().removeprefix('const translations = ').strip().rstrip(';'));n=0
def t(v,tag='span',attrs=''):
 global n
 n+=1;k=f'about-news.{n}';en,zh,ja,es=v;data[k]={'ja':ja,'es':es}
 return f'<{tag} data-copy-key="{k}" data-zh="{html.escape(zh,quote=True)}" {attrs}>{html.escape(en)}</{tag}>'
news=[
 dict(date='2026-10-16',url='https://smae.sues.edu.cn/98/2b/c22373a301099/page.htm',title=('University–industry collaboration in Shanghai','深化校企合作交流','上海で産学連携を協議','Colaboración entre universidad e industria'),copy=('Hirano and Shanghai University of Engineering Science discussed research, talent development, internships, and graduate employment. The visit also included a company presentation and student interviews.','平野与上海工程技术大学围绕科研合作、人才培养、实习实训及毕业生就业开展交流，并举办企业宣讲与现场面试。','平野と上海工程技術大学が研究、人材育成、インターンシップ、卒業生の就職について協議。企業説明会と学生面接も行われました。','Hirano y la Universidad de Ciencias de la Ingeniería de Shanghái abordaron investigación, formación, prácticas y empleo de graduados. La visita incluyó una presentación y entrevistas.'),source=('Shanghai University of Engineering Science','上海工程技术大学','上海工程技術大学','Universidad de Ciencias de la Ingeniería de Shanghái'),image='assets/news-university-hirano.jpg'),
 dict(date='2024-09-13',url='https://m.yunnan.cn/system/2024/09/13/033229239.shtml',title=('Hainan Hirano rolls out its first value-added vehicles','海南平野首批特种车辆加工增值产品下线','海南平野、加工付加価値車両の初出荷','Hainan Hirano presenta sus primeros vehículos de valor añadido'),copy=('Hainan Hirano’s first value-added special vehicles rolled out in Haikou. The report describes collaboration with Toyota Industrial Vehicles Shanghai and the integration of Hirano’s own battery systems.','海南平野首批特种车辆加工增值产品在海口下线。报道介绍了与丰田产业车辆（上海）的合作，以及自主研发动力电池系统的装配应用。','海南平野の初の加工付加価値特種車両が海口でラインオフ。報道では豊田産業車両（上海）との協業と、自社開発の動力電池システムの搭載を紹介しています。','Los primeros vehículos especiales con procesamiento de valor añadido de Hainan Hirano salieron de producción en Haikou, en colaboración con Toyota Industrial Vehicles Shanghai e integrando baterías propias de Hirano.'),source=('Yunnan.cn / Nanhai Net','云南网／南海网','雲南網／南海網','Yunnan.cn / Nanhai Net')),
 dict(date='2024-05-13',url='https://static.cninfo.com.cn/finalpage/2024-05-13/1220037803.PDF',title=('1.5 GWh sodium-ion framework agreement','签订不低于1.5 GWh钠电池购销框架合同','1.5 GWhのナトリウムイオン電池契約','Acuerdo marco de ion-sodio de 1,5 GWh'),copy=('PRET disclosed Highstar’s agreement with Hirano for at least 1.5 GWh of sodium-ion products, with staged deliveries planned from May 2024 to December 2026.','普利特公告披露，海四达与平野签订总量不低于1.5 GWh的钠电池购销框架合同，计划于2024年5月至2026年12月分批交付。','PRETは、海四達と平野が1.5 GWh以上のナトリウムイオン電池製品の売買枠組み契約を締結したと発表。分割納入の計画期間は2024年5月〜2026年12月です。','PRET anunció el acuerdo entre Highstar e Hirano para al menos 1,5 GWh de productos de ion-sodio, con entregas escalonadas previstas entre mayo de 2024 y diciembre de 2026.'),source=('PRET company announcement · PDF','普利特公司公告 · PDF','PRET企業公告 · PDF','Anuncio corporativo de PRET · PDF'))]
s='<section class="about-news wrap" id="news" aria-labelledby="news-heading"><div class="news-heading">'+t(('News','新闻动态','ニュース','Noticias'),'h2','id="news-heading"')+'</div><div class="news-layout">'
for i,item in enumerate(news):
 s+='<article class="news-card'+(' news-featured' if i==0 else '')+'"><a href="'+item['url']+'" target="_blank" rel="noopener noreferrer">'
 if item.get('image'):s+='<img class="news-photo" src="'+item['image']+'" alt="'+html.escape(item.get('imageAlt','Hirano representatives meeting faculty at Shanghai University of Engineering Science'),quote=True)+'" loading="lazy">'
 s+='<div class="news-copy"><time datetime="'+item['date']+'">'+item['date'].replace('-','.')+'</time>'+t(item['title'],'h3')+t(item['copy'],'p')+'<span class="news-source">'+t(item['source'])+'</span></div></a></article>'
s+='</div></section>'
p=R/'about.html';page=p.read_text();page=re.sub(r'<section class="about-news wrap"[\s\S]*?</section>','',page)
page=page.replace('<section class="about-community wrap">',s+'<section class="about-community wrap">')
if 'href="about-news.css' not in page:page=page.replace('</head>','<link rel="stylesheet" href="about-news.css"></head>')
p.write_text(page)
(R/'translations.js').write_text('const translations = '+json.dumps(data,ensure_ascii=False)+';\n')
Path('scripts/news-sources.json').write_text(json.dumps({'checked':'2026-11-10','items':news,'imageNote':'Yunnan article photographs could not be downloaded (403). The replacement card intentionally uses text only.','photoCredit':'School of Mechanical and Automotive Engineering, Shanghai University of Engineering Science. Photo from the linked 2026-10-16 report.'},ensure_ascii=False,indent=2))
print('Added 3 dated, source-linked news items in all four languages')
