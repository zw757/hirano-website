"""Recruitment content: published, non-commented text on Hirano's original pages."""
from pathlib import Path
import json,re,html
from urllib.parse import quote
R=Path('dist');data=json.loads((R/'translations.js').read_text().removeprefix('const translations = ').strip().rstrip(';'));n=0
def t(v,tag='span',attrs=''):
 global n
 n+=1;k=f'recruitment.{n}';en,zh,ja,es=v;data[k]={'ja':ja,'es':es}
 return f'<{tag} data-copy-key="{k}" data-zh="{html.escape(zh,quote=True)}" {attrs}>{html.escape(en)}</{tag}>'
campus=('Campus recruitment','校园招聘','新卒採用','Reclutamiento de graduados')
social=('Experienced professionals','社会招聘','中途採用','Profesionales con experiencia')
bachelor=('Bachelor’s degree or above','本科及以上','学士以上','Grado universitario o superior')
school=('High school or above','高中及以上','高校卒業以上','Educación secundaria superior o equivalente')
majors=('Relevant majors','专业要求','専攻分野','Áreas de estudio')
requirements=('Requirements','任职要求','応募要件','Requisitos')
roles=[
(('Mechanical design engineer','结构工程师','機械設計エンジニア','Ingeniero de diseño mecánico'),bachelor,5,majors,('Mechanical design, mechanical engineering, mechatronics, intelligent manufacturing, industrial robotics, or related mechanical disciplines.','机械设计、机械工程、机电一体化、智能制造、工业机器人等机械相关专业。','機械設計、機械工学、メカトロニクス、スマート製造、産業用ロボットなど、機械関連の専攻。','Diseño mecánico, ingeniería mecánica, mecatrónica, fabricación inteligente, robótica industrial o disciplinas mecánicas afines.')),
(('Embedded systems engineer','嵌入式工程师','組込みエンジニア','Ingeniero de sistemas embebidos'),bachelor,5,majors,('Hardware design, software engineering, computer engineering, electronic engineering, electrical engineering, intelligent manufacturing, or related disciplines.','硬件设计、软件工程、计算机工程、电子工程、电气工程、智能制造等相近专业。','ハードウェア設計、ソフトウェア工学、コンピューター工学、電子工学、電気工学、スマート製造などの関連専攻。','Diseño de hardware, ingeniería de software, informática, electrónica, ingeniería eléctrica, fabricación inteligente o disciplinas afines.')),
(('Big data analyst','大数据分析师','ビッグデータアナリスト','Analista de big data'),bachelor,3,majors,('Mathematics and applied mathematics, information and computational science, statistics, data science and big data technology, or related disciplines.','数学与应用数学、信息与计算科学、统计学、数据科学与大数据技术等相近专业。','数学・応用数学、情報・計算科学、統計学、データサイエンス・ビッグデータ技術などの関連専攻。','Matemáticas y matemáticas aplicadas, ciencias de la información y computación, estadística, ciencia de datos, tecnología de big data o disciplinas afines.')),
(('Wiring harness design engineer','线束设计工程师','ワイヤーハーネス設計エンジニア','Ingeniero de diseño de arneses eléctricos'),bachelor,3,majors,('Electrical engineering and automation, vehicle engineering with an electrical focus, electronic information engineering, measurement and control technology and instruments, mechanical design and manufacturing automation, or related disciplines.','电气工程及其自动化、车辆工程（电气方向）、电子信息工程、测控技术与仪器、机械设计制造及其自动化等相近专业。','電気工学・自動化、車両工学（電気分野）、電子情報工学、計測制御技術・機器、機械設計製造・自動化などの関連専攻。','Ingeniería eléctrica y automatización, ingeniería de vehículos con especialización eléctrica, ingeniería electrónica e información, medición y control e instrumentación, diseño mecánico y automatización de fabricación o disciplinas afines.')),
(('Process engineer','工艺工程师','生産技術エンジニア','Ingeniero de procesos'),bachelor,3,majors,('All majors considered. Science and engineering disciplines, and applicants who studied science in high school, are preferred.','专业不限，理工科优先，高中选修理科者优先。','専攻不問。理工系の専攻、高校で理系科目を選択した方を優先。','Se consideran todas las áreas de estudio. Se priorizan ciencias e ingeniería y candidatos con formación científica en secundaria.')),
(('Production staff','生产人员','製造スタッフ','Personal de producción'),school,20,requirements,('Previous factory production experience is preferred.','有工厂生产经验者优先。','工場での製造経験がある方を優先。','Se valora la experiencia previa en producción en fábrica.'))]
base=(R/'JoinUs.html').read_text();prefix=base[:base.index('<main')];suffix=base[base.index('<footer'):]
for file,title in [('CampusRecruitment.html',campus),('SocialRecruitment.html',social)]:
 head=re.sub(r'<title>.*?</title>',f'<title>{title[0]} | Hirano</title>',prefix)
 head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{title[0]} at Hirano. Explore recruitment information and requirements.">',head)
 head=head.replace('</head>','<link rel="stylesheet" href="recruitment.css"></head>')
 body='<main class="interior recruitment-page wrap"><div class="recruitment-top"><a class="recruitment-back" href="JoinUs.html">'+t(('Join us','加入我们','採用情報','Únete a nosotros'))+'</a><nav class="recruitment-tabs" aria-label="Recruitment routes">'
 for url,label in [('CampusRecruitment.html',campus),('SocialRecruitment.html',social)]:body+='<a href="'+url+'"'+(' aria-current="page"' if url==file else '')+'>'+t(label)+'</a>'
 body+='</nav></div><section class="recruitment-heading">'+t(title,'h1')
 if file=='CampusRecruitment.html':
  body+='<div class="recruitment-contact"><a href="mailto:zhaoting@hirano.com.cn">zhaoting@hirano.com.cn</a><a href="tel:+862159895111;ext=600">021-59895111-600</a></div></section>'
  body+='<section class="recruitment-jobs" aria-label="Campus recruitment positions"><div class="recruitment-columns" aria-hidden="true">'+t(('Position','招聘岗位','職種','Puesto'))+t(('Education','学历要求','学歴','Formación'))+t(('Openings','招聘人数','募集人数','Plazas'))+'<span></span></div>'
  for i,(role,degree,count,label,copy) in enumerate(roles):
   body+='<details class="recruitment-job"'+(' open' if i==0 else '')+'><summary>'+t(role,'span','class="recruitment-role"')+t(degree,'span','class="recruitment-degree"')+t((f'{count} openings',f'{count}人',f'{count}名',f'{count} plazas'),'span','class="recruitment-count"')+'<span class="recruitment-toggle" aria-hidden="true"></span></summary><div class="recruitment-job-body"><div>'+t(label,'h2')+t(copy,'p')+'</div><a class="company-cta" href="mailto:zhaoting@hirano.com.cn?subject='+quote('Application — '+role[0])+'">'+t(('Apply by email','邮件申请','メールで応募','Solicitar por correo'))+'</a></div></details>'
  body+='</section>'
 else:
  body+='</section><section class="recruitment-empty">'+t(('No vacancies currently listed','暂无已发布职位','現在掲載中の求人はありません','No hay vacantes publicadas actualmente'),'h2')+t(('No experienced-hire positions are currently listed. Explore campus opportunities or learn more about working at Hirano.','目前暂未发布社会招聘职位。您可以查看校园招聘，或了解平野的工作环境与福利待遇。','現在、中途採用の求人は掲載されていません。新卒採用や職場環境・福利厚生をご覧いただけます。','Actualmente no hay puestos publicados para profesionales con experiencia. Puedes consultar las oportunidades para graduados o conocer cómo es trabajar en Hirano.'),'p')+'<div class="recruitment-empty-actions"><a class="company-cta" href="CampusRecruitment.html">'+t(('Campus opportunities','查看校园招聘','新卒採用を見る','Oportunidades para graduados'))+'</a><a class="recruitment-back" href="JoinUs.html">'+t(('Life at Hirano','了解平野','Hiranoで働く','La vida en Hirano'))+'</a></div></section>'
 body+='</main>'
 (R/file).write_text(head+body+suffix)
# Keep the landing page and generator connected to these local routes.
for path in [R/'JoinUs.html',Path('scripts/join-us.py')]:
 s=path.read_text().replace('http://www.hirano.com.cn/CampusRecruitment.html','CampusRecruitment.html').replace('http://www.hirano.com.cn/SocialRecruitment.html','SocialRecruitment.html')
 if path.suffix=='.py':s=s.replace('href="http://www.hirano.com.cn/\'+url','href="\'+url')
 path.write_text(s)
(R/'translations.js').write_text('const translations = '+json.dumps(data,ensure_ascii=False)+';\n')
print('Created both recruitment pages from the published source content')

# Keep the recruitment content inline on the Join us landing page.
exec(Path('scripts/integrate-recruitment.py').read_text())

exec(Path('scripts/enhance-careers-gallery.py').read_text())
