import { HIRANO_BLUE } from "./lib/brand";
import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { Faq } from "./components/ui/faq";
const questions = {
  "products": [
    {
      "en": [
        "Can I replace a lead-acid battery without changing the vehicle?",
        "A matching voltage and physical fit are only the starting point. The assessment also needs the vehicle’s required battery weight, connector, mounting, and communication requirements. Send the vehicle and battery nameplates plus compartment measurements so Hirano can review the proposed conversion."
      ],
      "zh": [
        "铅酸电池换成锂电池，车辆需要改动吗？",
        "电压相同、尺寸装得下，只是初步条件。还需核对车辆要求的电池重量、接插件、安装方式及通信要求。请提供车辆和电池铭牌照片、电池舱尺寸，由平野评估改装方案。"
      ],
      "ja": [
        "鉛バッテリーから交換する際、車両の改造は必要ですか？",
        "電圧と寸法が合うだけでは判断できません。車両が要求するバッテリー重量、コネクター、固定方法、通信要件の確認も必要です。車両と電池の銘板写真、電池室の寸法をお送りいただき、交換可否をご相談ください。"
      ],
      "es": [
        "¿Puedo sustituir una batería de plomo sin modificar el vehículo?",
        "La tensión y las dimensiones son solo el punto de partida. También deben revisarse el peso de batería exigido por el vehículo, el conector, la sujeción y las comunicaciones. Envíe fotos de las placas del vehículo y la batería, y las medidas del compartimento para evaluar la conversión."
      ]
    },
    {
      "en": [
        "Can I keep using my current charger?",
        "Do not assume compatibility because the plug and voltage match. Battery chemistry, charging limits, and any charger-to-BMS communication must also match. Send the charger model and nameplate with the proposed battery details for a compatibility check before reuse."
      ],
      "zh": [
        "换电池后，原来的充电机还能用吗？",
        "不能仅凭插头和电压一致判断兼容性，还需核对电池体系、充电限制，以及充电机与 BMS 的通信要求。请提供充电机型号、铭牌和拟配电池信息，确认兼容后再继续使用。"
      ],
      "ja": [
        "現在の充電器をそのまま使えますか？",
        "プラグと電圧が一致していても、互換性があるとは限りません。電池の種類、充電制限、充電器とBMSの通信も確認が必要です。再利用前に、充電器の型式・銘板と交換予定の電池情報をご提示ください。"
      ],
      "es": [
        "¿Puedo seguir usando mi cargador actual?",
        "No dé por hecha la compatibilidad porque coincidan el enchufe y la tensión. También deben coincidir la química, los límites de carga y la comunicación con el BMS, si existe. Envíe el modelo y la placa del cargador junto con los datos de la batería para comprobarlo antes de reutilizarlo."
      ]
    },
    {
      "en": [
        "Will one charge last our full shift?",
        "Capacity alone cannot answer that. Share shift length, load patterns, operating hours, break times, and current energy use if available. Evaluate the battery and charger together against that schedule; a runtime estimate should state its workload and charging assumptions."
      ],
      "zh": [
        "充一次电能撑完一个班次吗？",
        "仅看电池容量无法判断。请提供班次时长、载荷情况、实际作业时间、休息间隔，以及已有的能耗记录。需要结合排班评估电池与充电机，续航估算也应明确负载和补电条件。"
      ],
      "ja": [
        "1回の充電で1シフト稼働できますか？",
        "容量だけでは判断できません。シフト時間、荷重、実稼働時間、休憩時間、可能であれば現在の消費電力量をお知らせください。バッテリーと充電器を運用計画に合わせて評価し、稼働時間の見積もりでは負荷と充電条件を明確にします。"
      ],
      "es": [
        "¿Una carga durará todo el turno?",
        "La capacidad por sí sola no basta para saberlo. Comparta la duración del turno, las cargas, las horas de uso, las pausas y el consumo actual si dispone de él. Evalúe batería y cargador con ese horario; la estimación debe indicar las condiciones de trabajo y carga asumidas."
      ]
    },
    {
      "en": [
        "What should we check for cold rooms or outdoor use?",
        "State the lowest operating and charging temperatures separately, along with condensation, rain, dust, and washdown exposure. Ask for the proposed system’s operating limits and any heating or protection provisions. A general battery type or IP rating does not answer every site requirement."
      ],
      "zh": [
        "冷库或户外使用，需要重点确认什么？",
        "请分别说明最低作业温度和充电温度，以及凝露、雨水、粉尘和冲洗情况。选型时应确认整套系统的使用限制，以及是否需要加热或额外防护，不能只凭电池类型或 IP 等级判断。"
      ],
      "ja": [
        "冷蔵庫内や屋外で使う場合、何を確認すべきですか？",
        "最低使用温度と最低充電温度を分け、結露、雨、粉塵、洗浄の条件もお知らせください。提案システムの使用範囲と加熱・保護対策を確認します。電池の種類やIP等級だけでは、現場のすべての要件を判断できません。"
      ],
      "es": [
        "¿Qué debemos comprobar para cámaras frigoríficas o uso exterior?",
        "Indique por separado las temperaturas mínimas de trabajo y carga, además de condensación, lluvia, polvo y lavado. Solicite los límites del sistema propuesto y las medidas de calefacción o protección necesarias. La química o el grado IP no resuelven todos los requisitos de la instalación."
      ]
    },
    {
      "en": [
        "How can we compare quotes fairly?",
        "Compare the complete installed system: usable energy, charger, connectors, vehicle integration, and installation scope. Then compare the stated cycle-life conditions, warranty limits, service arrangements, and delivery terms. A battery-only price can leave important project costs outside the comparison."
      ],
      "zh": [
        "比较不同供应商的报价，应该看哪些内容？",
        "请按完整交付系统比较：可用电量、充电机、接插件、车辆适配和安装范围。再核对循环寿命的测试条件、质保限制、售后安排与交付条款，避免只比较电池单价而遗漏项目成本。"
      ],
      "ja": [
        "見積もりを公平に比較するには？",
        "使用可能な電力量、充電器、コネクター、車両への適合、設置範囲を含むシステム全体で比較してください。サイクル寿命の条件、保証制限、保守体制、納入条件も確認します。電池単体の価格では、プロジェクト費用の一部が比較から漏れることがあります。"
      ],
      "es": [
        "¿Cómo podemos comparar presupuestos de forma justa?",
        "Compare el sistema instalado completo: energía utilizable, cargador, conectores, integración e instalación. Revise también las condiciones de vida útil, los límites de garantía, el servicio y la entrega. Comparar solo el precio de la batería puede dejar fuera costes importantes."
      ]
    }
  ],
  "contact": [
    {
      "en": [
        "We do not have drawings. Can we still request an assessment?",
        "Yes—start with clear photos of the vehicle and battery nameplates, battery compartment, connector, and existing charger. Include the compartment measurements and a description of daily use. If an item is unknown, mark it as unknown rather than guessing; detailed drawings may be needed later."
      ],
      "zh": [
        "没有图纸，也可以先咨询吗？",
        "可以先提供车辆和电池铭牌、电池舱、接插件及现有充电机的清晰照片，并附上电池舱尺寸与日常使用情况。不确定的数据请注明“未知”，无需猜测；后续评估可能仍需补充详细图纸。"
      ],
      "ja": [
        "図面がなくても相談できますか？",
        "まずは車両と電池の銘板、電池室、コネクター、現在の充電器の鮮明な写真をお送りください。電池室の寸法と日常の使用状況もご記入ください。不明な項目は推測せず「不明」としてください。後で詳細図面が必要になる場合があります。"
      ],
      "es": [
        "No tenemos planos. ¿Podemos solicitar una evaluación?",
        "Sí. Empiece con fotos claras de las placas del vehículo y la batería, el compartimento, el conector y el cargador actual. Incluya las medidas y el uso diario. Marque los datos desconocidos como tales; podrían necesitarse planos detallados más adelante."
      ]
    },
    {
      "en": [
        "What needs to be agreed before placing an order?",
        "Request written confirmation of the model, dimensions, weight, electrical interfaces, charger, and included installation or commissioning work. Also agree the acceptance criteria, documentation, delivery terms, and warranty. Make sure the quotation describes the whole agreed system, not just the battery."
      ],
      "zh": [
        "下单前，需要确认哪些事项？",
        "请书面确认型号、尺寸、重量、电气接口、充电机，以及是否包含安装或调试。同时约定验收标准、随货文件、交付条款与质保范围，确保报价覆盖双方确认的整套系统，而非只有电池。"
      ],
      "ja": [
        "注文前に何を合意しておくべきですか？",
        "型式、寸法、重量、電気インターフェース、充電器、設置・試運転の範囲を書面で確認してください。受入基準、書類、納入条件、保証も合意します。見積書が電池だけでなく、合意したシステム全体を含むことをご確認ください。"
      ],
      "es": [
        "¿Qué debemos acordar antes de realizar un pedido?",
        "Solicite confirmación escrita del modelo, dimensiones, peso, interfaces, cargador e instalación o puesta en marcha incluidas. Acuerde también los criterios de aceptación, documentos, entrega y garantía. El presupuesto debe describir todo el sistema acordado, no solo la batería."
      ]
    },
    {
      "en": [
        "Can we evaluate one vehicle before a fleet rollout?",
        "Ask Hirano about a pilot for your proposed model and quantity. Before ordering, agree what the trial will measure—fit, runtime, charging windows, and operator feedback—and who will handle installation and assessment. Pilot availability, cost, and any later fleet order should be confirmed in writing."
      ],
      "zh": [
        "整批更换前，可以先用一台车验证吗？",
        "请向平野确认拟选型号与数量是否可安排试用验证。订购前先约定验证内容，例如安装适配、续航、补电时间与操作反馈，并明确安装和评估责任。试用可行性、费用及后续批量采购条件需书面确认。"
      ],
      "ja": [
        "全車両への導入前に1台で評価できますか？",
        "対象の型式と数量について、試験導入が可能かご相談ください。注文前に、適合性、稼働時間、充電時間、操作者の評価などの確認項目と、設置・評価の担当を合意します。実施可否、費用、その後の一括導入条件は書面でご確認ください。"
      ],
      "es": [
        "¿Podemos probar un vehículo antes de equipar toda la flota?",
        "Consulte la posibilidad de una prueba para el modelo y la cantidad previstos. Antes de pedirla, acuerde qué se medirá: ajuste, autonomía, tiempos de carga y opinión de los operadores, además de quién instalará y evaluará. Confirme por escrito disponibilidad, coste y condiciones de un pedido posterior."
      ]
    },
    {
      "en": [
        "What should overseas buyers confirm about delivery and support?",
        "Include the destination country, delivery address, quantity, and target date in your enquiry. Ask which freight costs, battery transport documents, import responsibilities, commissioning, and local support are included. Delivery time and service coverage should be confirmed for the specific product and destination."
      ],
      "zh": [
        "海外采购，需要确认哪些交付和售后事项？",
        "咨询时请提供目的地国家、收货地址、数量与期望日期。请确认运费、电池运输文件、进口责任、调试及当地支持是否包含在内。交期和服务范围应按具体产品与目的地确认。"
      ],
      "ja": [
        "海外への納入やサポートでは何を確認すべきですか？",
        "納入先の国、住所、数量、希望日をお知らせください。運賃、電池輸送書類、輸入手続きの責任、試運転、現地サポートの含有範囲をご確認ください。納期と対応範囲は、製品と納入先ごとに確認が必要です。"
      ],
      "es": [
        "¿Qué deben confirmar los compradores internacionales sobre entrega y soporte?",
        "Indique país, dirección, cantidad y fecha prevista. Pregunte qué transporte, documentos para la batería, responsabilidades de importación, puesta en marcha y soporte local están incluidos. Los plazos y la cobertura deben confirmarse para el producto y destino concretos."
      ]
    },
    {
      "en": [
        "What warranty and after-sales terms should we request?",
        "Ask for the warranty period, any cycle or energy-throughput limits, capacity-retention criteria, and exclusions in writing. Clarify the fault-reporting process and responsibility for diagnosis, labour, replacement parts, and freight. Do not assume that every component or overseas service cost has the same coverage."
      ],
      "zh": [
        "质保与售后条款，应该怎么确认？",
        "请书面确认质保期限、是否设有循环次数或累计能量限制、容量保持率标准及免责条件。同时明确报障流程，以及检测、人工、备件和运费由谁承担，不要默认所有部件或海外服务费用均适用同一保障范围。"
      ],
      "ja": [
        "保証・アフターサービスの条件はどう確認すればよいですか？",
        "保証期間、サイクル数や累積電力量の制限、容量維持の基準、対象外条件を書面で確認してください。不具合の連絡方法と、診断、作業、交換部品、輸送の費用負担も明確にします。すべての部品や海外対応費用が同じ保証範囲とは限りません。"
      ],
      "es": [
        "¿Qué condiciones de garantía y posventa debemos solicitar?",
        "Pida por escrito el periodo, los límites de ciclos o energía acumulada, los criterios de capacidad retenida y las exclusiones. Aclare cómo notificar fallos y quién asume diagnóstico, mano de obra, piezas y transporte. No presuponga la misma cobertura para todos los componentes o servicios en el extranjero."
      ]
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
 return <Faq key={language} items={items} accent={HIRANO_BLUE} avatar={<img src="assets/hirano-symbol.svg" alt="" width={32} height={32} />} />;
}
document.querySelectorAll<HTMLElement>("[data-hirano-faq]").forEach(el=>{
 createRoot(el).render(<HiranoFaq page={el.dataset.hiranoFaq as keyof typeof questions}/>);
});
