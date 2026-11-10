"""Concise About content based on Hirano's company introduction and history graphic."""
from pathlib import Path
import json,html,re,shutil
R=Path('dist');p=R/'translations.js';data=json.loads(p.read_text().removeprefix('const translations = ').strip().rstrip(';'));number=0

def t(en,zh,ja,es,tag='span',attrs=''):
 global number
 number+=1;key=f'about-company.{number}';data[key]={'ja':ja,'es':es}
 return f'<{tag} data-copy-key="{key}" data-zh="{html.escape(zh,quote=True)}" {attrs}>{html.escape(en)}</{tag}>'

overview='<section class="about-overview wrap" id="overview"><div>'+t('Industrial vehicle energy systems','工业车辆能源系统','産業車両のエネルギーシステム','Sistemas de energía para vehículos industriales',tag='h2')
overview+=t('Founded in 2001, Hirano combines research, manufacturing, and trade to develop batteries, chargers, and energy storage systems for industrial vehicles.','平野成立于2001年，集研发、制造与贸易于一体，为工业车辆开发动力电池、充电机和储能系统。','2001年設立のHiranoは、研究開発・製造・貿易を一体化し、産業車両向けのバッテリー、充電器、蓄電システムを開発しています。','Fundada en 2001, Hirano reúne investigación, fabricación y comercio para desarrollar baterías, cargadores y almacenamiento para vehículos industriales.',tag='p')
overview+=t('Its in-house battery management and intelligent charging work together as a vehicle–battery–charging system, supported by remote monitoring and maintenance capabilities.','自主研发的电池管理系统与智能充电机协同工作，构建“车—电—充”一体化系统，并提供远程监测与运维能力。','自社開発BMSとスマート充電器が連携し、車両・バッテリー・充電を一体化。遠隔監視・保守機能も備えています。','La gestión propia de baterías y la carga inteligente trabajan como un sistema vehículo–batería–cargador, con funciones de supervisión y mantenimiento remotos.',tag='p')+'</div><div class="about-capabilities">'
capabilities=[
(('Charging control','充电控制','充電制御','Control de carga'),('Charging curves adapt to battery status and health.','根据电池状态与健康度调整充电曲线。','電池の状態と健全性に応じて充電曲線を調整。','Curvas de carga adaptadas al estado y la salud de la batería.')),
(('Discharge management','放电管理','放電管理','Gestión de descarga'),('State-of-charge estimates and load prediction guide power limits.','通过电量估算与负载预测管理放电功率。','充電状態の推定と負荷予測に基づき出力を管理。','Estimaciones de carga y previsión de demanda para gestionar la potencia.')),
(('System integration','系统协同','システム統合','Integración del sistema'),('The battery, charger, and vehicle are considered together.','统筹电池、充电机与车辆的适配与协同。','バッテリー、充電器、車両を一体で考えます。','Batería, cargador y vehículo evaluados como un conjunto.'))]
for i,(title,copy) in enumerate(capabilities):overview+='<article><span class="about-capability-number" aria-hidden="true">0'+str(i+1)+'</span><div>'+t(*title,tag='h3')+t(*copy,tag='p')+'</div></article>'
overview+='</div></section>'
# Selected dates and milestones transcribed from the company's published history.png.
eras=[('2001–2011',[
('2001-12','2001.12',('Founded in Shanghai','上海平野成立','上海で設立','Fundación en Shanghái'),('Hirano begins its industrial vehicle energy business.','平野开启工业车辆能源业务。','産業車両向けエネルギー事業を開始。','Comienza la actividad de energía para vehículos industriales.')),
('2003-03','2003.03',('Toyota and LECIP','携手丰田与 LECIP','トヨタ・LECIPとの協業','Toyota y LECIP'),('Cooperation starts on Japan-made onboard forklift chargers.','开展日本车载式叉车充电机合作。','日本製フォークリフト車載充電器の協業を開始。','Cooperación en cargadores a bordo para carretillas japonesas.')),
('2004-02','2004.02',('Forklift charger supply','配套叉车充电机','充電器の供給拡大','Suministro de cargadores'),('Onboard chargers support Nichiyu and Komatsu forklifts.','为 NICHIYU 与 KOMATSU 叉车配套车载式充电机。','ニチユ・小松のフォークリフト向け車載充電器を供給。','Cargadores a bordo para carretillas Nichiyu y Komatsu.')),
('2010-03','2010.03',('Electronic charger R&D','电子式充电机研发','電子式充電器の開発','Desarrollo de cargadores'),('A new electronic charger development project is launched.','电子式充电机开发立项。','電子式充電器の開発プロジェクトを開始。','Inicio de un proyecto de desarrollo de cargadores electrónicos.'))]),
('2013–2019',[
('2013-10','2013.10',('High-tech recognition','获高新技术企业认定','ハイテク企業に認定','Reconocimiento tecnológico'),('Hirano receives Shanghai high-tech enterprise recognition.','获上海市高新技术企业称号。','上海市のハイテク企業に認定。','Reconocimiento como empresa de alta tecnología de Shanghái.')),
('2014-07','2014.07',('DC/DC development','拓展 DC/DC 产品','DC/DC製品の開発','Desarrollo de DC/DC'),('DC/DC converter products are developed for Jungheinrich in Germany.','为德国永恒力配套开发 DC/DC 转换器。','ドイツのユングハインリッヒ向けDC/DCコンバーターを開発。','Desarrollo de convertidores DC/DC para Jungheinrich en Alemania.')),
('2016-06','2016.06',('Qingpu production site','落户青浦出口加工区','青浦の生産拠点','Centro de producción Qingpu'),('Shanghai Hirano moves into the Qingpu Export Processing Zone.','上海平野落户青浦出口加工区。','上海平野が青浦輸出加工区に進出。','Shanghai Hirano se instala en la zona de procesamiento de exportaciones de Qingpu.')),
('2018-12','2018.12',('Remote battery monitoring','电池远程监控上线','遠隔監視を開始','Supervisión remota'),('The lithium battery monitoring system enters official operation.','自主开发的锂电池远程监控系统正式运行。','自社開発のリチウム電池遠隔監視システムが正式稼働。','Entra en funcionamiento el sistema de supervisión remota de baterías de litio.'))]),
('2020–2024',[
('2020-07','2020.07',('Hainan Hirano founded','海南平野成立','海南平野を設立','Fundación de Hainan Hirano'),('Hainan Hirano New Energy is established in the Hainan Free Trade Zone.','在海南自贸区成立海南平野新能源有限公司。','海南自由貿易区に海南平野新能源を設立。','Se crea Hainan Hirano New Energy en la zona de libre comercio de Hainan.')),
('2022-09','2022.09',('Komatsu battery production','小松配套锂电池量产','小松向け電池を量産','Producción para Komatsu'),('Lithium battery production begins for Komatsu forklifts and excavators.','配套小松叉车与挖掘机的锂电池产品量产。','小松のフォークリフト・掘削機向けリチウム電池を量産。','Comienza la producción de baterías de litio para carretillas y excavadoras Komatsu.')),
('2023-03','2023.03',('CONEXPO appearance','亮相 CONEXPO','CONEXPOに出展','Presencia en CONEXPO'),('A Komatsu excavator charging solution is shown at CONEXPO-CON/AGG in the United States.','小松配套挖掘机充电设备亮相美国 CONEXPO-CON/AGG 展会。','小松掘削機向け充電設備を米国のCONEXPO-CON/AGGで展示。','Una solución de carga para excavadoras Komatsu se presenta en CONEXPO-CON/AGG, Estados Unidos.')),
('2024-02','2024.02',('Overseas service network','拓展海外服务网络','海外サービス網を拡大','Red de servicio internacional'),('Sales and after-sales outlets are established in Thailand, Vietnam, Mexico, and other markets.','在泰国、越南、墨西哥等地设立销售与售后网点。','タイ、ベトナム、メキシコなどに販売・アフターサービス拠点を設置。','Se establecen puntos de venta y posventa en Tailandia, Vietnam, México y otros mercados.'))])]
history='<section class="company-history wrap" id="history"><div class="history-heading">'+t('Company history','发展历程','会社の歩み','Nuestra historia',tag='h2')+'<div class="history-tabs" role="tablist" aria-label="Company history periods">'
for i,(label,_) in enumerate(eras):history+=f'<button type="button" id="history-tab-{i}" role="tab" aria-selected="{str(i==0).lower()}" aria-controls="history-panel-{i}" tabindex="{0 if i==0 else -1}">{label}</button>'
history+='</div></div>'
for i,(_,events) in enumerate(eras):
 history+=f'<div id="history-panel-{i}" class="history-panel" role="tabpanel" aria-labelledby="history-tab-{i}" tabindex="0"'+(' hidden' if i else '')+'><ol class="history-milestones">'
 for date,label,title,copy in events:history+='<li><time datetime="'+date+'">'+label+'</time><span class="history-node" aria-hidden="true"></span>'+t(*title,tag='h3')+t(*copy,tag='p')+'</li>'
 history+='</ol></div>'
history+='</section>'
social='<section class="about-community wrap"><figure><img src="assets/community-support.png" loading="lazy" alt="Community education support gathering"></figure><div>'+t('Supporting education','公益助学','教育への支援','Apoyo a la educación',tag='h2')+t('The Hirano Guilan Foundation, initiated by chairman Wu Kunxiu, supports students from families facing financial hardship. Education and community support are part of Hirano’s wider social commitment.','由董事长吴坤秀先生发起的平野桂兰基金会，持续为困难家庭学生提供助学支持，以实际行动回馈社会。','呉坤秀会長が設立した平野桂蘭基金会は、経済的に困難な家庭の学生を支援。教育と地域社会への貢献に取り組んでいます。','La Fundación Hirano Guilan, impulsada por el presidente Wu Kunxiu, apoya a estudiantes de familias con dificultades económicas como parte del compromiso social de Hirano.',tag='p')+'</div></section>'
p=R/'about.html';s=p.read_text()
for cls in ['about-overview wrap','company-history wrap','about-community wrap']:
 # Only used when this generator is re-run; sections have no nested section elements.
 s=re.sub(r'<section class="'+re.escape(cls)+r'"[\s\S]*?</section>','',s)
a=s.index('</section>',s.index('<section class="about-banner"'))+len('</section>');s=s[:a]+overview+s[a:]
a=s.index('<section class="markets"');s=s[:a]+history+social+s[a:]
s=s.replace('</head>','<link rel="stylesheet" href="about-content.css"></head>') if 'about-content.css' not in s else s
if 'src="about.js' not in s:s=s.replace('</body>','<script src="about.js"></script></body>')
p.write_text(s)
(R/'translations.js').write_text('const translations = '+json.dumps(data,ensure_ascii=False)+';\n')
shutil.copyfile('../reference/gbc1.png',R/'assets/community-support.png')
print('Added concise overview, three capability rows, 12 milestones in 3 periods, and education support')
