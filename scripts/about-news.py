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
 dict(date='2024-03-07',url='https://cn.highstar.com/companynews/269',title=('Sodium-ion battery packs tested in concept forklifts','钠离子电池组开展概念叉车应用验证','コンセプトフォークリフトでナトリウムイオン電池を検証','Baterías de ion-sodio a prueba en carretillas conceptuales'),copy=('Highstar reported that its sodium-ion cells and Hirano-developed battery packs were undergoing validation in Komatsu’s 1.5-tonne concept electric forklift project.','海四达报道，其钠离子电芯与平野开发的电池组，正在小松1.5吨级概念电动叉车项目中开展应用验证。','海四達は、自社のナトリウムイオン電池セルと平野開発の電池パックが、小松の1.5トン級コンセプト電動フォークリフトで検証中と発表しました。','Highstar informó de la validación de sus celdas de ion-sodio y de baterías desarrolladas por Hirano en un proyecto de carretilla eléctrica conceptual Komatsu de 1,5 toneladas.'),source=('Highstar · concept image','海四达 · 概念图','海四達 · コンセプト画像','Highstar · imagen conceptual'),image='assets/news-sodium-forklift.png',imageAlt='Concept electric forklifts pictured in Highstar’s article'),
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
Path('scripts/news-sources.json').write_text(json.dumps({'checked':'2026-11-10','items':news,'additionalPhotoCredit':'Highstar concept image, republished at https://news.cnpowder.com.cn/75672.html; asset https://img2.cnpowder.com.cn/img/daily/2024/03/09/083455_294306_newsimg_news.png','photoCredit':'School of Mechanical and Automotive Engineering, Shanghai University of Engineering Science. Photo from the linked 2026-10-16 report.'},ensure_ascii=False,indent=2))
print('Added 3 dated, source-linked news items in all four languages')
