"""Join Us content adapted from the company's published recruitment page."""
from pathlib import Path
import re,json,html
R=Path('dist');data=json.loads((R/'translations.js').read_text().removeprefix('const translations = ').strip().rstrip(';'));n=0
def t(en,zh,ja,es,tag='span',attrs=''):
 global n
 n+=1;k=f'careers.{n}';data[k]={'ja':ja,'es':es}
 return f'<{tag} data-copy-key="{k}" data-zh="{html.escape(zh,quote=True)}" {attrs}>{html.escape(en)}</{tag}>'
join=('Join us','加入我们','採用情報','Únete a nosotros')
# Put the new page in both shared navigation locations.
for p in R.glob('*.html'):
 s=p.read_text()
 if 'href="JoinUs.html"' not in s:
  s=s.replace('<a href="contact.html"', '<a href="JoinUs.html" data-zh="加入我们">Join us</a><a href="contact.html"',1)
  a=s.index('<nav class="footer-nav"');b=s.index('</nav>',a)
  footer=s[a:b].replace('<a href="contact.html"','<a href="JoinUs.html" data-zh="加入我们">Join us</a><a href="contact.html"')
  s=s[:a]+footer+s[b:]
 p.write_text(s)
data['加入我们']={'ja':'採用情報','es':'Únete a nosotros'}
base=(R/'contact.html').read_text();prefix=base[:base.index('<main')];suffix=base[base.index('<footer'):]
prefix=re.sub(r'<title>.*?</title>','<title>Join us | Hirano</title>',prefix)
prefix=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Explore working at Hirano: employee benefits, workplace, team activities, and recruitment opportunities.">',prefix)
prefix=prefix.replace('href="contact.html" aria-current="page"','href="contact.html"').replace('href="JoinUs.html" data-zh','href="JoinUs.html" aria-current="page" data-zh')
prefix=prefix.replace('</head>','<link rel="stylesheet" href="careers.css"></head>')
suffix=re.sub(r'<script src="components/faq\.js(?:\?[^"]*)?"></script>','',suffix)
body='<main class="interior careers-page"><section class="careers-hero wrap"><div>'+t(*join,tag='h1')+t('Build industrial energy systems with us.','与我们一起，打造工业能源系统。','産業のエネルギーを、ともにつくる。','Construye con nosotros la energía de la industria.',tag='p',attrs='class="careers-lead"')+t('Founded in 2001, Hirano develops, manufactures, and supplies lithium battery packs and fast chargers for industrial vehicles. Its products are used by manufacturers including Toyota Industries, Komatsu, Mitsubishi Logisnext, and Jungheinrich.','平野成立于2001年，研发、制造并销售工业车辆动力锂电池组和快速充电机，产品应用于丰田自动织机、小松、三菱罗吉克森斯特及德国永恒力等工业车辆制造商。','2001年設立のHiranoは、産業車両用リチウム電池パックと急速充電器を開発・製造・販売。豊田自動織機、小松、三菱ロジスネクスト、ユングハインリッヒなどのメーカーで採用されています。','Fundada en 2001, Hirano desarrolla, fabrica y suministra baterías de litio y cargadores rápidos para vehículos industriales, utilizados por fabricantes como Toyota Industries, Komatsu, Mitsubishi Logisnext y Jungheinrich.',tag='p')+'<a class="company-cta" href="#opportunities">'+t('Explore opportunities','查看招聘信息','採用情報を見る','Ver oportunidades')+'</a></div><figure><img src="assets/careers-hj4.png" alt="Hirano production workshop" fetchpriority="high"></figure></section>'
body+='<section class="careers-benefits wrap">'+t('Employee benefits','福利待遇','福利厚生','Beneficios',tag='h2')+'<div class="careers-benefit-grid">'
benefits=[(('Social insurance & housing fund','五险一金','社会保険・住宅積立金','Seguro social y fondo de vivienda'),('Contributions begin when employees join the company.','入职即为员工缴纳五险一金。','入社時から社会保険・住宅積立金を拠出します。','Las aportaciones comienzan al incorporarse a la empresa.')),(('Workwear provided','免费工装','制服支給','Ropa de trabajo'),('The company provides work clothing free of charge.','公司免费为员工提供工作服装。','会社が作業服を無償で支給します。','La empresa proporciona ropa de trabajo sin coste.')),(('Annual team trip','团建活动','社員旅行','Viaje anual de equipo'),('A company-organised group trip takes place each year.','每年组织一次大型旅游活动。','年に一度、会社主催の社員旅行を実施します。','Se organiza un viaje en grupo cada año.')),(('Work meals','工作餐','食事提供','Comidas de trabajo'),('Meals are provided during the working day.','公司提供工作餐。','勤務日の食事を提供します。','Se proporcionan comidas durante la jornada laboral.'))]
for i,(title,copy) in enumerate(benefits):body+='<article><span class="careers-number" aria-hidden="true">'+str(i+1).zfill(2)+'</span>'+t(*title,tag='h3')+t(*copy,tag='p')+'</article>'
body+='</div></section><section class="careers-workplace wrap">'+t('Our workplace','工作环境','職場環境','Nuestro entorno',tag='h2')+'<div class="careers-work-grid">'
for name,alt in [('hj3.jpg','Staff lounge with large windows'),('hj2.jpg','Meeting room at Hirano'),('hj1.jpg','Landscaped grounds at Hirano')]:body+='<img src="assets/careers-'+name+'" alt="'+alt+'" loading="lazy">'
body+='</div></section><section class="careers-team wrap">'+t('Life at Hirano','团队生活','Hiranoでのひととき','La vida en Hirano',tag='h2')+'<div class="careers-gallery" tabindex="0" role="region" aria-label="Hirano team activity photographs">'
for i in range(1,8):
 if (R/f'assets/careers-tj{i}.jpg').exists():body+=f'<img src="assets/careers-tj{i}.jpg" alt="Hirano team activity {i}" loading="lazy">'
body+='</div></section><section class="careers-opportunities wrap" id="opportunities">'+t('Opportunities','招聘信息','採用情報','Oportunidades',tag='h2')+'<div class="careers-role-grid">'
for title,copy,label,url in [(('Campus recruitment','校园招聘','新卒採用','Recién graduados'),('Start your career at Hirano.','在平野开启职业旅程。','Hiranoでキャリアをスタート。','Comienza tu carrera en Hirano.'),('View campus recruitment','查看校园招聘','新卒採用を見る','Ver oportunidades para graduados'),'CampusRecruitment.html'),(('Experienced professionals','社会招聘','中途採用','Profesionales con experiencia'),('Bring your experience to our team.','与平野团队分享您的经验与专长。','あなたの経験を、私たちのチームへ。','Aporta tu experiencia a nuestro equipo.'),('View professional recruitment','查看社会招聘','中途採用を見る','Ver oportunidades profesionales'),'SocialRecruitment.html')]:
 body+='<article>'+t(*title,tag='h3')+t(*copy,tag='p')+'<a class="company-cta" href="http://www.hirano.com.cn/'+url+'">'+t(*label)+'</a></article>'
body+='</div></section></main>'
(R/'JoinUs.html').write_text(prefix+body+suffix)
(R/'translations.js').write_text('const translations = '+json.dumps(data,ensure_ascii=False)+';\n')
exec(Path('scripts/refine-careers.py').read_text())
print('Created multilingual Join Us page and shared navigation links')
