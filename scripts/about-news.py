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
 dict(date='2024-09-13',url='https://m.yunnan.cn/system/2024/09/13/033229239.shtml',title=('Hainan Hirano rolls out its first value-added vehicles','海南平野首批特种车辆加工增值产品下线','海南平野、加工付加価値車両の初出荷','Hainan Hirano presenta sus primeros vehículos de valor añadido'),copy=('Hainan Hirano’s first value-added special vehicles rolled out in Haikou. The report describes collaboration with Toyota Industrial Vehicles Shanghai and the integration of Hirano’s own battery systems.','海南平野首批特种车辆加工增值产品在海口下线。报道介绍了与丰田产业车辆（上海）的合作，以及自主研发动力电池系统的装配应用。','海南平野の初の加工付加価値特種車両が海口でラインオフ。報道では豊田産業車両（上海）との協業と、自社開発の動力電池システムの搭載を紹介しています。','Los primeros vehículos especiales con procesamiento de valor añadido de Hainan Hirano salieron de producción en Haikou, en colaboración con Toyota Industrial Vehicles Shanghai e integrando baterías propias de Hirano.'),source=('Yunnan.cn / Nanhai Net · Photo: People.cn, Niu Liangyu','云南网／南海网 · 图片：人民网 牛良玉','雲南網／南海網 · 写真：人民網・牛良玉','Yunnan.cn / Nanhai Net · Foto: People.cn, Niu Liangyu'),image='assets/news-hainan-rollout.jpg',imageAlt='Hainan Hirano vehicle rollout ceremony; photograph by People.cn reporter Niu Liangyu'),
 dict(date='2024-03-07',url='https://cn.highstar.com/companynews/269',
 title=('Sodium-ion battery trials for electric forklifts','钠离子电池在电动叉车中开展应用验证','電動フォークリフト向けナトリウムイオン電池の実証','Pruebas de baterías de ion-sodio para carretillas eléctricas'),
 copy=('Highstar reports that its sodium-ion cells and a battery pack developed by Shanghai Hirano are being tested in Komatsu’s 1.5-ton concept electric forklift.','海四达报道，其新型钠离子电芯与上海平野开发的电池组，正在小松1.5吨级概念电动叉车项目中进行应用验证。','海四達は、自社のナトリウムイオンセルと上海平野が開発した電池パックを、小松の1.5トン級コンセプト電動フォークリフトで実証中と発表しました。','Highstar informa de pruebas de sus celdas de ion-sodio y un paquete desarrollado por Shanghai Hirano en una carretilla eléctrica conceptual de Komatsu de 1,5 toneladas.'),
 source=('Highstar · Concept vehicle image','海四达 · 概念车辆图片','海四達 · コンセプト車両画像','Highstar · Imagen del vehículo conceptual'),
 image='assets/news-sodium-forklift.png',imageAlt='Komatsu concept electric forklift shown in Highstar’s sodium-ion battery report')]

news.extend([
 dict(date='2024-08-30',url='https://www.rjetech.com/col34/34',
 title=('Toyota and Hirano visit Tianyi Energy','日本丰田与上海平野莅临天弋能源考察交流','豊田と上海平野が天弋能源を訪問','Toyota e Hirano visitan Tianyi Energy'),
 copy=('Representatives from Toyota Industries and Shanghai Hirano visited Tianyi Energy on August 29 to tour its exhibition hall, R&D testing centre, and smart factory, and discuss potential cooperation.','8月29日，日本丰田自动织机与上海平野代表一行到访天弋能源，参观展厅、研发测试中心与智能工厂，交流技术与合作机会。','8月29日、豊田自動織機と上海平野の代表団が天弋能源を訪問。展示ホール、研究開発・試験センター、スマート工場を見学し、協業の可能性について意見交換しました。','Representantes de Toyota Industries y Shanghai Hirano visitaron Tianyi Energy el 29 de agosto para conocer su sala de exposición, centro de pruebas de I+D y fábrica inteligente, y explorar posibles colaboraciones.'),
 source=('Tianyi Energy / RJE Tech','天弋能源／融捷能源','天弋能源／融捷能源','Tianyi Energy / RJE Tech'),
 image='assets/news-toyota-tianyi.jpg',imageAlt='Toyota Industries and Shanghai Hirano representatives visiting Tianyi Energy; photograph from Tianyi Energy'),
 dict(date='2019-12-24',url='https://www.spacechina.com/n25/n2014789/n2014809/c2790695/content.html',
 title=('Battery systems for Daxing Airport ground vehicles','为大兴机场地面车辆提供锂电动力','大興空港の地上車両向け電池システム','Baterías para vehículos de tierra del aeropuerto de Daxing'),
 copy=('China Space News reports on the delivery of 20 Toyota baggage tractors to Beijing Daxing International Airport, describing Hirano’s collaboration with Shanghai Power Energy Storage and Toyota on their battery power systems.','《中国航天报》报道了20台套丰田行李牵引车交付北京大兴国际机场，并介绍了平野与上海动力储能公司、日本丰田在锂电动力系统方面的合作。','中国航天報は、北京大興国際空港への豊田製手荷物牽引車20台分の納入と、その電池動力システムにおける平野、上海動力儲能、豊田の協力を紹介しています。','China Space News informa de la entrega de 20 tractores de equipaje Toyota al aeropuerto de Pekín-Daxing y de la colaboración entre Hirano, Shanghai Power Energy Storage y Toyota en sus sistemas de baterías.'),
 source=('China Space News / CASC','中国航天报／中国航天科技集团','中国航天報／中国航天科技集団','China Space News / CASC'),
 image='assets/wordmark.png',imageAlt='Hirano company logo',imageStyle='brand')
])
news.sort(key=lambda item:item['date'],reverse=True)
for item in news:
 if item.get('image')=='assets/news-sodium-forklift.png':item['imageStyle']='contain'

s='<section class="about-news wrap" id="news" aria-labelledby="news-heading"><div class="news-heading">'+t(('News','新闻动态','ニュース','Noticias'),'h2','id="news-heading"')+'</div><div class="news-layout">'
for i,item in enumerate(news):
 s+='<article class="news-card'+(' news-featured' if i==0 else '')+(' news-'+item['imageStyle'] if item.get('imageStyle') else '')+'"><a href="'+item['url']+'" target="_blank" rel="noopener noreferrer">'
 if item.get('image'):s+='<img class="news-photo" src="'+item['image']+'" alt="'+html.escape(item.get('imageAlt','Hirano representatives meeting faculty at Shanghai University of Engineering Science'),quote=True)+'" loading="lazy">'
 s+='<div class="news-copy"><time datetime="'+item['date']+'">'+item['date'].replace('-','.')+'</time>'+t(item['title'],'h3')+t(item['copy'],'p')+'<span class="news-source">'+t(item['source'])+'</span></div></a></article>'
s+='</div></section>'
p=R/'about.html';page=p.read_text();page=re.sub(r'<section class="about-news wrap"[\s\S]*?</section>','',page)
page=re.sub(r'<section class="about-community wrap"[^>]*>',lambda m:s+m.group(),page,count=1)
if 'href="about-news.css' not in page:page=page.replace('</head>','<link rel="stylesheet" href="about-news.css"></head>')
p.write_text(page)
(R/'translations.js').write_text('const translations = '+json.dumps(data,ensure_ascii=False)+';\n')
Path('scripts/news-sources.json').write_text(json.dumps({'checked':'2026-11-10','items':news,'additionalPhotoCredits':{'tianyi':{'credit':'Tianyi Energy / RJE Tech','article':'https://www.rjetech.com/col34/34','image':'https://www.rjetech.com/upload/image/2024-09/1725527872484.jpg'},'hainan':{'credit':'People.cn / Niu Liangyu','article':'https://hi.people.com.cn/n2/2025/0126/c231190-41121648.html','image':'http://hi.people.com.cn/NMediaFile/2025/0126/LOCAL1737871920311JFGR9LXIIU.jpg'},'sodium':{'credit':'Highstar concept vehicle image, republished by China Powder Network','article':'https://cn.highstar.com/companynews/269','image':'https://img2.cnpowder.com.cn/img/daily/2024/03/09/083455_294306_newsimg_news.png'}},'photoCredit':'School of Mechanical and Automotive Engineering, Shanghai University of Engineering Science. Photo from the linked 2026-10-16 report.'},ensure_ascii=False,indent=2))
print(f'Added {len(news)} dated, source-linked news items in all four languages')
