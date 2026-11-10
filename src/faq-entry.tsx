import { HIRANO_BLUE } from "./lib/brand";
import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { Faq } from "./components/ui/faq";
const questions = {
products: [
{
en:["What products does Hirano offer?","Hirano offers industrial vehicle battery packs, fast chargers, energy storage systems, and battery technologies including sodium-ion and semi-solid batteries."],
zh:["平野提供哪些产品？","平野提供工业车辆动力电池包、快速充电机、储能系统，以及钠离子和半固态电池等电池技术。"],
ja:["Hiranoはどのような製品を提供していますか？","産業車両用バッテリーパック、急速充電器、蓄電システム、ナトリウムイオンや半固体電池などの技術を提供しています。"],
es:["¿Qué productos ofrece Hirano?","Baterías para vehículos industriales, cargadores rápidos, sistemas de almacenamiento y tecnologías como baterías de sodio y semisólidas."]
},
{
en:["Can a battery system be tailored to our vehicle?","Hirano develops custom battery systems around the equipment structure, protection requirements, and working conditions. Share your vehicle model and power requirements so the team can assess a suitable configuration."],
zh:["能否根据我们的车辆定制电池系统？","平野可根据设备结构、防护要求和使用工况开发定制电池系统。请提供车型和动力需求，由团队评估合适的配置。"],
ja:["車両に合わせたバッテリーシステムは可能ですか？","機器の構造、保護要件、使用環境に合わせて開発します。車種と動力要件をお知らせいただければ、適した構成を検討します。"],
es:["¿Se puede adaptar la batería a nuestro vehículo?","Hirano desarrolla sistemas a medida según la estructura, la protección y las condiciones de trabajo. Comparta el modelo del vehículo y sus requisitos para evaluar una configuración adecuada."]
},
{
en:["What charging voltages are available?","The charger range covers DC 24 V to 800 V, with onboard and stationary options. Compatibility depends on the battery system; confirm the specification with Hirano before selecting a charger."],
zh:["充电机支持哪些电压？","充电机系列覆盖 DC 24 V 至 800 V，提供车载型和放置型。具体适配取决于电池系统，选型前请与平野确认规格。"],
ja:["対応する充電電圧は？","DC 24 V〜800 Vの車載型・据置型があります。適合性はバッテリーシステムによるため、選定前に仕様をご確認ください。"],
es:["¿Qué tensiones de carga están disponibles?","La gama cubre de 24 V a 800 V CC, con opciones integradas y estacionarias. Confirme la compatibilidad con Hirano antes de elegir un cargador."]
},
{
en:["How do I choose the right system?","Start with the vehicle model, operating voltage, battery capacity, duty cycle, and available charging time. Send these details through the Contact page so Hirano can discuss the appropriate battery and charger combination."],
zh:["如何选择合适的系统？","请先准备车型、工作电压、电池容量、作业周期和可用充电时间。通过联系页面提交这些信息，平野团队将与您沟通电池和充电机的适配方案。"],
ja:["適切なシステムの選び方は？","車種、動作電圧、容量、稼働サイクル、充電可能時間をご用意ください。お問い合わせページからご連絡いただき、組み合わせをご相談ください。"],
es:["¿Cómo elijo el sistema adecuado?","Prepare el modelo, la tensión, la capacidad, el ciclo de trabajo y el tiempo disponible para cargar. Envíelos desde Contacto para consultar la combinación adecuada."]
}
],
contact: [
{
en:["What should I include in my enquiry?","Include your name, company, email, vehicle model, operating voltage, and a short description of your application. If you are replacing an existing battery, include its capacity and dimensions where available."],
zh:["咨询时需要提供哪些信息？","请提供姓名、公司、邮箱、车型、工作电压及应用场景简介。如需更换现有电池，也请提供已知的容量和尺寸。"],
ja:["問い合わせには何を記載すればよいですか？","お名前、会社名、メールアドレス、車種、動作電圧、用途をご記入ください。既存電池の交換では、容量や寸法もお知らせください。"],
es:["¿Qué debo incluir en mi consulta?","Nombre, empresa, correo, modelo del vehículo, tensión y una descripción del uso. Si sustituye una batería, incluya su capacidad y dimensiones si las conoce."]
},
{
en:["How does the message form work?","The form opens a draft in your email application addressed to hirano@hirano.com.cn. Review it and send it from there. If your email app does not open, you can email that address directly."],
zh:["留言表单如何使用？","表单会在您的邮件应用中打开一封发送至 hirano@hirano.com.cn 的草稿。请核对后发送。如果邮件应用未打开，也可直接向该邮箱发送咨询。"],
ja:["メッセージフォームの使い方は？","メールアプリに hirano@hirano.com.cn 宛の下書きが開きます。内容をご確認のうえ送信してください。開かない場合は直接メールでお問い合わせください。"],
es:["¿Cómo funciona el formulario?","Abre un borrador dirigido a hirano@hirano.com.cn en su aplicación de correo. Revíselo y envíelo allí. Si no se abre, escriba directamente a esa dirección."]
},
{
en:["Where is Hirano based?","The Shanghai headquarters is at 77 Songhuang Road, Qingpu District, Shanghai, China. The switchboard is +86 21 5989 5111."],
zh:["平野总部在哪里？","上海总部位于中国上海市青浦区崧煌路77号。总机电话：+86 21 5989 5111。"],
ja:["Hiranoの所在地は？","上海本社は中国上海市青浦区崧煌路77号です。代表電話は +86 21 5989 5111 です。"],
es:["¿Dónde está Hirano?","La sede está en 77 Songhuang Road, distrito de Qingpu, Shanghái, China. Teléfono: +86 21 5989 5111."]
},
{
en:["Does Hirano serve customers outside China?","Hirano’s systems are used in markets across Asia, South America, North America, Europe, and Oceania. Tell the team your destination country to discuss product suitability and delivery arrangements."],
zh:["平野是否服务海外客户？","平野的系统已应用于亚洲、南美洲、北美洲、欧洲及大洋洲市场。请告知目的地国家，以便团队沟通产品适用性与交付安排。"],
ja:["中国国外にも対応していますか？","アジア、南米、北米、欧州、オセアニアで導入されています。適合性や納入についてご相談いただく際は、納入先の国をお知らせください。"],
es:["¿Hirano atiende a clientes fuera de China?","Sus sistemas se utilizan en Asia, Sudamérica, Norteamérica, Europa y Oceanía. Indique el país de destino para consultar la idoneidad del producto y la entrega."]
}
]
};
function HiranoFaq({ page }: { page: keyof typeof questions }) {
 const getLanguage = () => document.documentElement.lang.split("-")[0];
 const [language,setLanguage] = useState(getLanguage);
 useEffect(() => {
  const update = () => setLanguage(getLanguage());
  document.addEventListener("hirano:languagechange",update);
  return () => document.removeEventListener("hirano:languagechange",update);
 },[]);
 const items=questions[page].map((entry,i)=>{
  const [question,answer]=entry[language as keyof typeof entry] || entry.en;
  return {id:page+"-"+i,question,answer};
 });
 return <Faq key={language} items={items} accent={HIRANO_BLUE} avatar={<span className="faq-avatar">H</span>} />;
}
document.querySelectorAll<HTMLElement>("[data-hirano-faq]").forEach(el=>{
 createRoot(el).render(<HiranoFaq page={el.dataset.hiranoFaq as keyof typeof questions}/>);
});
