# ADR-111609: اختيار مزود Cloud (Cloud Provider Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111609 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§12.2 المزودون الستة والمصفوفة (§12.3 — Security Capabilities وGovernment Compliance وData Residency **Critical**) — **والحرفية الحاكمة: "يجب اختيار مزود الاستضافة بناءً على متطلبات المشروع الفعلية، وليس بناءً على شهرة المزود أو انتشار استخدامه"** و**"لا يوجد مزود معتمد حالياً"** — **والجسد**: صفر Cloud Account ولا Cloud Credentials (§27 حرفياً).

## بيان المشكلة (Problem)

أي مزود يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (المتطلبات الفعلية لا الشهرة) · المصفوفة (Critical ×3) · §4.1 (السيادة) · نمط "لا أداة لمجرد شهرة" السلفي (D-111215 — لا flip) · §27.

## البدائل (Options)

1. **AWS/Azure/GCP فوراً بالشهرة** — مرفوض: الحرفية صريحة ("وليس بناءً على شهرة المزود أو انتشار استخدامه") و§27.
2. **Government Cloud حصراً دائماً** — مرفوض: العميل الأول يحدد (Discovery — §29) — لا افتراض موحد (§4.1).
3. **بلا تقييم أصلاً** — مرفوض: INF-006 هدف معلن — والتقييم المحايد مطلوب.

## القرار المقترح (Proposed Decision)

تأجيل **الاختيار** بقرار معتمد بعد Stage 1 Discovery (Workload Requirements · Hosting Constraints · Data Residency · Cost Constraints — §29) — والمصفوفة إطار التقييم بالCritical الثلاثية حاكمة — والمزودون الستة مرشحون متساوون قبل المقارنة — والتفصيل: [D-111607](../engineering/infrastructure/cloud-provider-evaluation.md).

## العواقب (Consequences)

إيجابية: اختيار مسند بالمقارنة المحايدة — لا ارتباط مبكر (Vendor Lock-in Medium/High بالمصفوفة). سلبية: بلا مزود — القرار بالمرحلة التالية للDiscovery.

## المخاطر (Risks)

Premature Cloud Selection (§26) وData Residency Violation (§26) — "Provider Evaluation" و"Jurisdictional Review" تعالجان حرفياً.

## الأثر الأمني (Security Impact)

Security Capabilities وGovernment Compliance وData Residency Critical — عوامل فصل القرار.

## الأثر التشغيلي (Operational Impact)

صفر أعباء — الاختيار بقرار.

## الأثر على الاختبار (Testing Impact)

الاختبارات الحية بلا Cloud — لا اعتمادية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111607](../engineering/infrastructure/cloud-provider-evaluation.md).
