# ADR-111608: نموذج النشر السحابي (Cloud Deployment Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111608 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§12.1 النماذج الستة (Public · Private · Hybrid · Government Cloud · On-Premises · Multi-Cloud) والحرفية الحاكمة: **"GOVSTACK NEXUS قد يحتاج مستقبلاً إلى دعم نماذج استضافة مختلفة تبعاً لمتطلبات الحكومات والعملاء، لكن ذلك لا يعني أن MVP يجب أن يبدأ بـ Multi-Cloud Architecture"** — و§4.1: **"لا يجوز افتراض أن جميع الحكومات يمكنها استخدام نفس نموذج الاستضافة أو نفس مزود Cloud"** — **والجسد**: صفر Cloud فعلي (§27).

## بيان المشكلة (Problem)

أي نموذج نشر سحابي يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية المزدوجة (لا Multi-Cloud بالمبدئ · لا افتراض موحد للحكومات) · النماذج الستة · Portability مبدأ التصميم (§4) · §27.

## البدائل (Options)

1. **Multi-Cloud بالمبدئ** — مرفوض: الحرفية صريحة ("لا يعني أن MVP يجب أن يبدأ بـ Multi-Cloud Architecture") و§20.4.
2. **Public Cloud وحيد نهائياً** — مرفوض: §4.1 ("لا يجوز افتراض أن جميع الحكومات يمكنها استخدام نفس نموذج") — والسيادة قيد تصميم.
3. **On-Premises حصراً** — مرفوض: قيود المنصة العالمية (قابلية النشر المختلفة) — التصميم يسمح بالنماذج.

## القرار المقترح (Proposed Decision)

نموذج **البداية-الأحادية-بقابلية-التعدد**: نموذج واحد مبدئياً (يحدده Discovery — المرجح النمطي Public Cloud بسيط أو Government Cloud حسب العميل الأول) — والتصميم بPortability تقليل الارتباط (§4) — والحكومات المختلفة نماذج مختلفة لاحقاً بقراراتها (الحرفية الأولى) — وMulti-Cloud متأخراً بمتطلبات مثبتة (§20.4 — لا flip) — والتفصيل: [D-111607](../engineering/infrastructure/cloud-provider-evaluation.md).

## العواقب (Consequences)

إيجابية: بداية بسيطة — التصميم لا يقفل المستقبل السيادي. سلبية: بلا Cloud فعلي — النموذج بقرار.

## المخاطر (Risks)

Premature Cloud Selection (§26) — "Provider Evaluation" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Data Residency وGovernment Compliance Critical (§12.3) — قيود النموذج.

## الأثر التشغيلي (Operational Impact)

صفر أعباء سحابية — النموذج بقرار.

## الأثر على الاختبار (Testing Impact)

البيئات المحلية الحية مستقلة عن النموذج — لا ارتباط.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111607](../engineering/infrastructure/cloud-provider-evaluation.md).
