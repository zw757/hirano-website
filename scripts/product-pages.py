"""Generate Hirano product detail pages from the original product information."""
from pathlib import Path
import json,html,re
R=Path('dist')
translations=json.loads((R/'translations.js').read_text().removeprefix('const translations = ').strip().rstrip(';'))
serial=0
def t(en,zh,ja,es,tag='span',attrs=''):
 global serial
 serial+=1;key=f'product-detail.{serial}'
 translations[key]={'ja':ja,'es':es}
 return f'<{tag} data-copy-key="{key}" data-zh="{html.escape(zh,quote=True)}" {attrs}>{html.escape(en)}</{tag}>'
def h(v,level='h2'):return t(*v,tag=level)
def para(v):return t(*v,tag='p')
def txt(v):return t(*v)
ALL=('All products','全部产品','すべての製品','Todos los productos')
ASK=('Enquire about this product','咨询此产品','この製品について問い合わせる','Consultar este producto')
RELATED=('Other products','其他产品','その他の製品','Otros productos')
FEATURES=('System capabilities','系统能力','システムの特長','Capacidades del sistema')
APPLICATIONS=('Applications','应用场景','用途','Aplicaciones')
CONTACT_TITLE=('Discuss your requirements','告诉我们您的需求','ご要望をお聞かせください','Cuéntenos qué necesita')
CONTACT_BODY=('Tell us about your equipment, operating voltage, and charging needs.','请告诉我们您的设备类型、工作电压与充电需求。','機器の種類、動作電圧、充電の要件をお知らせください。','Indíquenos el equipo, la tensión de trabajo y sus necesidades de carga.')
P=[
 dict(file='battery.html',n='01',name=('Lithium battery packs','动力锂电池包','リチウムイオンバッテリーパック','Baterías de ion-litio'),img='lithium-cutout.webp',illustration='lithium',interest='Industrial batteries',intro=('Battery packs with in-house battery management for forklifts, electric transport equipment, and construction machinery.','搭载自主研发的电池管理系统，为叉车、电动运输设备与工程机械提供动力。','自社開発BMSを搭載し、フォークリフト、電動搬送機器、建設機械に電力を供給します。','Baterías con gestión propia para carretillas elevadoras, equipos de transporte eléctrico y maquinaria de construcción.'),facts=[('BMS','自主研发','自社開発','Desarrollo propio'),('Vehicle integration','车辆适配','車両への適合','Integración en vehículos'),('Thermal management','热管理','熱管理','Gestión térmica')],
 features=[
 (('In-house BMS','自主研发 BMS','自社開発BMS','BMS propio'),('Battery status monitoring, management, and protection.','实现电池状态采集、管理与保护。','バッテリー状態の監視、管理、保護を行います。','Supervisión, gestión y protección del estado de la batería.')),
 (('Safety design','安全设计','安全設計','Diseño de seguridad'),('FMEA, wiring design, and protection against water and dust.','涵盖 FMEA、线束设计与防水防尘设计。','FMEA、配線設計、防水・防塵設計に対応します。','FMEA, diseño del cableado y protección frente al agua y al polvo.')),
 (('Pack structure','包体结构','パック構造','Estructura del paquete'),('Structural design considers a low centre of gravity, weight, and temperature uniformity.','结构设计兼顾低重心、轻量化与温度均匀性。','低重心、軽量化、温度の均一性を考慮した構造設計。','Diseño que considera un centro de gravedad bajo, el peso y la uniformidad térmica.')),
 (('Development testing','开发测试','開発試験','Pruebas de desarrollo'),('Compression, high temperature and humidity, cycle life, pack life, and temperature characteristics.','开展挤压、高温高湿、循环寿命、整包寿命与温度特性测试。','圧縮、高温高湿、サイクル寿命、パック寿命、温度特性を試験します。','Ensayos de compresión, temperatura y humedad elevadas, ciclos, vida del paquete y comportamiento térmico.'))],
 table_title=('Battery models','电池型号','バッテリーモデル','Modelos de batería'),headers=[('Model','型号','型式','Modelo'),('Voltage','电压','電圧','Tensión'),('Capacity','容量','容量','Capacidad'),('Energy','电量','電力量','Energía')],rows=[['LB-48456-003-A0','48 V','456 Ah','21.88 kWh'],['FB25P-LB48420-MY-B80','48 V','420 Ah','20.16 kWh'],['8FBN25-48560W433-HNN-D2','48 V','560 Ah','26.88 kWh']],
 application_intro=('The battery pack, BMS, and charger work together as a vehicle power system. Configuration depends on the vehicle and its operating requirements.','电池包、BMS 与充电机协同组成车辆动力系统，配置需结合车辆及实际工况确定。','バッテリーパック、BMS、充電器が車両の動力システムとして連携。車両と稼働条件に応じて構成します。','La batería, el BMS y el cargador trabajan como un sistema de energía para el vehículo. La configuración depende del vehículo y de sus condiciones de uso.'),applications=[('Forklifts','叉车','フォークリフト','Carretillas elevadoras'),('Electric transport equipment','电动运输设备','電動搬送機器','Equipos de transporte eléctrico'),('Construction machinery','工程机械','建設機械','Maquinaria de construcción')]),
 dict(file='chargers.html',n='02',name=('Fast chargers','高频快速充电机','急速充電器','Cargadores rápidos'),img='charger-cutout.webp',illustration='charger',interest='Fast chargers',intro=('Charging equipment for industrial vehicle batteries, with onboard and stationary options across DC 24 V to 800 V.','面向工业车辆电池系统，覆盖 DC 24 V 至 800 V，支持车载式与放置型充电需求。','産業車両用バッテリー向けの充電器。DC 24 V〜800 Vに対応し、車載型と据置型を用意しています。','Equipos de carga para baterías de vehículos industriales, con opciones a bordo y estacionarias de CC de 24 V a 800 V.'),facts=[('DC 24–800 V','DC 24–800 V','DC 24–800 V','CC 24–800 V'),('Onboard','车载式','車載型','A bordo'),('Stationary','放置型','据置型','Estacionarios')],
 features=[
 (('Battery compatibility','电池适配','バッテリーへの適合','Compatibilidad con baterías'),('Select the charger to suit the battery voltage, capacity, and charging requirements.','根据电池电压、容量与补能需求选择充电机。','電池電圧、容量、充電要件に合わせて充電器を選択します。','Selección del cargador según la tensión, capacidad y necesidades de carga de la batería.')),
 (('Onboard charging','车载充电','車載充電','Carga a bordo'),('For vehicle-mounted installation, mobile operations, and charging at the point of use.','适用于随车配置、移动作业与现场补能。','車載設置、移動作業、現場での充電に対応。','Para instalación en el vehículo, operaciones móviles y carga en el lugar de trabajo.')),
 (('Stationary charging','固定充电','据置充電','Carga estacionaria'),('For factories, warehouses, and dedicated charging areas.','适用于工厂、仓库与固定充电区域。','工場、倉庫、専用充電エリア向け。','Para fábricas, almacenes y zonas de carga dedicadas.')),
 (('System integration','系统集成','システム統合','Integración del sistema'),('Coordinated operation with the battery pack and BMS as a complete energy system.','与电池包及 BMS 协同工作，构成完整能源系统。','バッテリーパックとBMSが連携するエネルギーシステム。','Funcionamiento coordinado con la batería y el BMS como un sistema completo de energía.'))],
 table_title=('Charger models','充电机型号','充電器のモデル','Modelos de cargador'),headers=[('Model','型号','型式','Modelo'),('Battery range','适用电池','対応バッテリー','Baterías compatibles'),('Published specification','产品参数','公開仕様','Especificación publicada')],rows=[['YP15-E200A-48V-380V 3PH B3','48 V · 200–600 Ah',('Max. output current: 200 A ±3%','最大输出电流：200 A ±3%','最大出力電流：200 A ±3%','Corriente de salida máx.: 200 A ±3%')],['YP15-E200A-48V-380V-3PH-BX2_4','48 V · 200–600 Ah',('Protection rating: IP43','防护等级：IP43','保護等級：IP43','Grado de protección: IP43')],['YP18-E200A-36V~96V-200V-3PH-3','36–96 V · 200–600 Ah',('Rated power: 28 kVA','额定功率：28 kVA','定格電力：28 kVA','Potencia nominal: 28 kVA')]],
 application_intro=('Charging solutions cover vehicle-mounted use, fixed charging locations, and battery-system integration.','充电方案涵盖车载补能、固定充电位与电池系统集成。','車載での充電、固定充電拠点、バッテリーシステム統合に対応します。','Soluciones para carga a bordo, puntos de carga fijos e integración con el sistema de baterías.'),applications=[('Factories','工厂','工場','Fábricas'),('Warehouses','仓库','倉庫','Almacenes'),('Mobile operations','移动作业','移動作業','Operaciones móviles')]),
 dict(file='EnergyStorage.html',n='03',name=('Energy storage','储能系统','蓄電システム','Almacenamiento de energía'),img='storage-cutout.webp',illustration='storage',interest='Energy storage',intro=('Energy storage systems for second-life vehicle batteries, off-grid power, and site energy needs.','围绕动力电池梯次利用，为离网供电与现场用能提供储能系统。','車載バッテリーの二次利用、オフグリッド電源、現場のエネルギー需要に対応する蓄電システム。','Sistemas de almacenamiento para una segunda vida de baterías de vehículos, suministro aislado y necesidades energéticas locales.'),facts=[('Second-life batteries','动力电池梯次利用','バッテリーの二次利用','Segunda vida de baterías'),('Container systems','集装箱式系统','コンテナ型システム','Sistemas en contenedor'),('Off-grid power','离网供电','オフグリッド電源','Suministro aislado')],
 features=[
 (('Battery reuse','动力电池再利用','バッテリーの再利用','Reutilización de baterías'),('Storage applications give vehicle batteries a further role in energy supply.','拓展动力电池在储能与供电场景中的再利用。','車載バッテリーを蓄電・電力供給用途へ展開。','Aplicaciones de almacenamiento que dan a las baterías de vehículos otra función en el suministro energético.')),
 (('Site integration','现场集成','現場への統合','Integración local'),('Combine battery packs and energy management around the site’s power requirements.','结合电池包与能量管理，匹配现场供电需求。','現場の電力要件に合わせ、バッテリーパックとエネルギー管理を組み合わせます。','Combinación de baterías y gestión energética según las necesidades eléctricas de cada instalación.'))],
 cases=[
 (('Nagoya, Japan','日本名古屋','日本・名古屋','Nagoya, Japón'),('Energy storage','储能应用','蓄電用途','Almacenamiento'),('Industrial and commercial storage, backup power, and energy scheduling.','面向工商业储能、备用供电与能源调度。','産業・業務用蓄電、バックアップ電源、エネルギー運用向け。','Para almacenamiento industrial y comercial, respaldo y programación energética.')),
 (('Rwanda','卢旺达','ルワンダ','Ruanda'),('Off-grid power station','离网电站','オフグリッド発電所','Estación aislada'),('Local power supply where grid coverage is limited.','面向电网覆盖不足区域的现场供电需求。','系統電力の整備が十分でない地域への電力供給。','Suministro local en zonas con cobertura eléctrica limitada.')),
 (('Storage-equipped chargers','带储能充电器','蓄電機能付き充電器','Cargadores con almacenamiento'),('Compact systems','小型系统','小型システム','Sistemas compactos'),('A product direction for low-power storage, mobile charging, and emergency supply.','面向小功率储能、移动补能与应急供电的产品方向。','小容量蓄電、移動充電、非常用電源に向けた製品開発。','Una línea de productos para almacenamiento de baja potencia, carga móvil y suministro de emergencia.'))]),
 dict(file='NewTechnology.html',n='04',name=('Battery technology','新一代电池技术','次世代バッテリー技術','Tecnología de baterías'),img='technology-cutout.webp',illustration='technology',interest='Other',intro=('New energy-system technologies for industrial vehicles, including sodium-ion batteries, semi-solid batteries, wireless charging, and water cooling.','面向工业车辆，推进钠离子电池、半固态电池、无线充电与水冷电池等新技术应用。','ナトリウムイオン、半固体電池、ワイヤレス充電、水冷など、産業車両向けの次世代エネルギー技術。','Tecnologías para vehículos industriales: baterías de ion-sodio y semisólidas, carga inalámbrica y refrigeración por agua.'),facts=[('Sodium-ion','钠离子电池','ナトリウムイオン','Ion-sodio'),('Wireless charging','无线充电','ワイヤレス充電','Carga inalámbrica'),('Thermal management','热管理','熱管理','Gestión térmica')],
 features=[
 (('Sodium-ion batteries','钠离子电池','ナトリウムイオン電池','Baterías de ion-sodio'),('For industrial vehicle power systems, with ongoing validation of safety, low-temperature performance, cycle life, and cost.','面向工业车辆动力系统，持续验证安全性、低温性能、循环寿命与成本表现。','産業車両向けに、安全性、低温特性、サイクル寿命、コストを継続的に検証。','Para sistemas de vehículos industriales, con validación continua de seguridad, rendimiento a baja temperatura, ciclos y coste.')),
 (('Semi-solid batteries','半固态电池','半固体電池','Baterías semisólidas'),('A technology direction under validation for safety and cycle life.','面向安全性与循环寿命提升的前瞻验证方向。','安全性とサイクル寿命の向上を目指す検証段階の技術。','Una línea tecnológica en validación para mejorar la seguridad y la vida útil.')),
 (('Wireless charging','无线充电','ワイヤレス充電','Carga inalámbrica'),('Non-contact charging under validation for convenient charging and automated operations.','面向便捷补能与无人化作业的非接触式充电技术，处于验证阶段。','充電の利便性と無人運用に向け、非接触充電を検証中。','Carga sin contacto en validación para facilitar la carga y las operaciones automatizadas.')),
 (('Water-cooled batteries','水冷式电池','水冷式バッテリー','Baterías refrigeradas por agua'),('Thermal-management development for high loads, long operating hours, and demanding environments.','面向高负载、长时间运行与复杂环境的热管理技术验证。','高負荷、長時間稼働、厳しい環境に向けた熱管理技術を検証。','Desarrollo de gestión térmica para cargas elevadas, jornadas prolongadas y entornos exigentes.'))],
 stages=[
 (('In production / on sale','已量产／已销售','量産・販売中','En producción / venta'),[('LFP battery packs','LFP 动力锂电池包','LFPバッテリーパック','Baterías LFP'),('Fast chargers','高频快速充电机','急速充電器','Cargadores rápidos'),('In-house BMS','自主研发 BMS','自社開発BMS','BMS propio')]),
 (('Application expansion','推广／应用拓展','導入拡大','Ampliación de aplicaciones'),[('Sodium-ion forklift batteries','钠离子叉车电池','フォークリフト用ナトリウムイオン電池','Baterías de ion-sodio para carretillas'),('Portable sodium-ion batteries','小型便携钠电池','小型携帯ナトリウムイオン電池','Baterías portátiles de ion-sodio'),('Second-life energy storage','动力电池梯次利用储能','二次利用バッテリーによる蓄電','Almacenamiento de segunda vida')]),
 (('Validation / demonstration','验证／展示阶段','検証・実証段階','Validación / demostración'),[('Semi-solid batteries','半固态电池','半固体電池','Baterías semisólidas'),('Wireless chargers','无线充电机','ワイヤレス充電器','Cargadores inalámbricos'),('Water-cooled batteries','水冷式电池','水冷式バッテリー','Baterías refrigeradas por agua')])],
 table_title=('Portable sodium-ion battery','小型便携钠电池','小型携帯ナトリウムイオン電池','Batería portátil de ion-sodio'),headers=[('Specification','参数','仕様','Especificación'),('Value','数值','数値','Valor')],rows=[ [('Rated voltage','额定电压','定格電圧','Tensión nominal'),'48 V'],[('Rated capacity','额定容量','定格容量','Capacidad nominal'),'15 Ah'],[('Rated energy','额定电量','定格電力量','Energía nominal'),'720 Wh'],[('Instantaneous discharge','瞬间放电电流','瞬間放電電流','Descarga instantánea'),'350 A · 5 s'],[('Weight','重量','質量','Peso'),'16.5 kg ±1 kg'],[('Protection rating','防护等级','保護等級','Grado de protección'),'IP43']])
]
base=(R/'products.html').read_text();prefix=base[:base.index('<main')];suffix=re.sub(r'<script src="components/faq\.js(?:\?[^"]*)?"></script>','',base[base.index('<footer'):])
for p in P:
 title=p['name'][0]
 head=re.sub(r'<title>.*?</title>',f'<title>{title} | Hirano</title>',prefix)
 head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{html.escape(p["intro"][0],quote=True)}">',head)
 head=head.replace('</head>','<link rel="stylesheet" href="product-details.css"></head>')
 head=head.replace('<link rel="stylesheet" href="components/faq.css">','')
 body='<main class="interior product-detail"><div class="wrap detail-top"><a class="detail-back" href="products.html">'+txt(ALL)+'</a><nav class="product-tabs" aria-label="Product categories">'
 for q in P:body+=f'<a href="{q["file"]}"'+(' aria-current="page"' if p==q else '')+'>'+txt(q['name'])+'</a>'
 body+='</nav></div><section class="detail-hero wrap"><div class="detail-intro">'+h(p['name'],'h1')+para(p['intro'])+'<div class="detail-actions"><a class="company-cta" href="contact.html?product='+p['file'].removesuffix('.html')+'#enquiryForm">'+txt(ASK)+'</a></div></div><figure class="detail-product"><span class="detail-number" aria-hidden="true">'+p['n']+'</span><img src="assets/'+p['img']+'" alt="'+html.escape(title)+'" fetchpriority="high"></figure></section>'
 body+='<div class="detail-facts wrap">'+''.join('<div><span class="detail-fact-dot" aria-hidden="true"></span>'+txt(v)+'</div>' for v in p['facts'])+'</div>'
 if p.get('stages'):
  body+='<section class="detail-section wrap">'+h(('Technology stages','技术阶段','技術段階','Etapas tecnológicas'))+'<div class="detail-stage-grid">'
  for i,(name,items) in enumerate(p['stages']):body+='<article><span class="detail-index" aria-hidden="true">0'+str(i+1)+'</span>'+h(name,'h3')+'<ul>'+''.join('<li>'+txt(v)+'</li>' for v in items)+'</ul></article>'
  body+='</div></section>'
 body+='<section class="detail-section wrap">'+h(FEATURES)+'<div class="detail-feature-grid">'
 for i,(name,copy) in enumerate(p['features']):body+='<article><span class="detail-index" aria-hidden="true">'+str(i+1).zfill(2)+'</span>'+h(name,'h3')+para(copy)+'</article>'
 body+='</div></section>'
 if p.get('table_title'):
  body+='<section class="detail-section wrap" id="specifications">'+h(p['table_title'])+'<div class="detail-table-scroll" tabindex="0" role="region" aria-label="Product specifications"><table><caption class="visually-hidden">'+html.escape(title)+' specifications</caption><thead><tr>'+''.join('<th scope="col">'+txt(v)+'</th>' for v in p['headers'])+'</tr></thead><tbody>'
  for row in p['rows']:
   body+='<tr>'+''.join(('<th scope="row">' if i==0 else '<td>')+(txt(v) if isinstance(v,tuple) else html.escape(v)) +('</th>' if i==0 else '</td>') for i,v in enumerate(row))+'</tr>'
  body+='</tbody></table></div></section>'
 if p.get('cases'):
  body+='<section class="detail-section wrap">'+h(APPLICATIONS)+'<div class="detail-case-grid">'
  for location,name,copy in p['cases']:body+='<article>'+h(location,'h3')+'<div class="detail-case-type">'+txt(name)+'</div>'+para(copy)+'</article>'
  body+='</div></section>'
 if p.get('applications'):
  body+='<section class="detail-section detail-applications wrap"><div>'+h(APPLICATIONS)+para(p['application_intro'])+'</div><ul>'+''.join('<li>'+txt(v)+'</li>' for v in p['applications'])+'</ul></section>'
 body+='<section class="detail-enquiry wrap"><div>'+h(CONTACT_TITLE)+para(CONTACT_BODY)+'</div><a class="company-cta" href="contact.html?product='+p['file'].removesuffix('.html')+'#enquiryForm">'+txt(ASK)+'</a></section>'
 body+='<section class="detail-section wrap detail-related">'+h(RELATED)+'<div class="detail-related-grid">'
 for q in P:
  if p==q:continue
  body+='<a href="'+q['file']+'"><img loading="lazy" src="assets/illustration-'+q['illustration']+'.svg" alt="">'+h(q['name'],'h3')+'</a>'
 body+='</div></section></main>'
 (R/p['file']).write_text(head+body+suffix)
from refine_battery_page import refine
refine()
(R/'translations.js').write_text('const translations = '+json.dumps(translations,ensure_ascii=False)+';\n')
# Product cards and full-page search now use the dedicated local detail routes.
p=R/'app.js';s=p.read_text().replace('href="http://www.hirano.com.cn/${link}"','href="${link}"').replace("link.href = 'http://www.hirano.com.cn/' + page;","link.href = page;")
needle=" const input = document.querySelector('#productInterest');"
s=s if "const requestedProduct" in s else s.replace(needle,needle+"\n const requestedProduct = {battery:'Industrial batteries',chargers:'Fast chargers',EnergyStorage:'Energy storage',NewTechnology:'Other'}[new URLSearchParams(location.search).get('product')];\n if (requestedProduct) input.value = requestedProduct;")
p.write_text(s)
print('Created four multilingual product pages and connected cards, search, and enquiry links')
