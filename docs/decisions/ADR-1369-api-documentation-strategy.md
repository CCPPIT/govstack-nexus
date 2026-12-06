# ADR-1369: استراتيجية توثيق الـAPI (API Documentation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1369 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: API Documentation = OpenAPI ("API Contracts") — **والقائم**: packages/api-contracts/openapi/api-v1.yaml (العقد المشترك مع الواجهة — FE-009) + REST_FRAMEWORK مركزي + shared/api/responses.py (المغلف القياسي) — ومولدات التوثيق (drf-spectacular وغيرها) غير مثبتة — وفحص العقد الآلي فجوة CI مسجلة.

## بيان المشكلة (Problem)

أي استراتيجية توثيق OpenAPI تُعتمد (يدوي بالعقد المشترك · مولد من DRF) دون انجراف؟

## محددات القرار (Decision Drivers)

العقد القائم حي · §25 (لا تثبيت) · حرفية §7.3 ("لا تُضاف لمجرد الشيوع") · فجوة فحص العقد المسجلة.

## البدائل (Alternatives)

1. **drf-spectacular الآن** — مرفوض: §25 + "لا تتم إضافة مكتبة لمجرد أنها شائعة" — ببوابة §7.2 عند الحاجة.
2. **توثيق يدوي موازٍ للعقد** — مرفوض: مصدران يفترقان — انجراف حرفي.
3. **بلا توثيق** — مرفوض: العقد API-First قائم ويُتقاسم مع الواجهة.

## القرار المقترح (Proposed Decision)

العقد المشترك api-v1.yaml **المصدر الوحيد للتوثيق والاتفاق** (API-First حرفياً) — أي توليد آلي من DRF يقيَّم ببوابة المعايير السبعة عند أول حاجة — وفحص العقد الآلي يُغلق بقراره (فجوة CI المسجلة) — التفصيل: [BE-006](../engineering/development-environment/backend/drf-environment-specification.md).

## العواقب (Consequences)

إيجابية: مصدر حقيقة واحد للـAPI بين الطرفين. سلبية: الفحص الآلي معلق بقراره — التوثيق يدوي بالعقد حالياً.

## المخاطر (Risks)

API Contract Drift (High — §24) — المعالج الحرفي (OpenAPI Governance) هذا القرار.

## الأثر الأمني (Security Impact)

العقد المرجعي يوثق المخارج — لا مخارج ظلية.

## الأثر التشغيلي (Operational Impact)

تقاسم العقد مع الواجهة حي (FE-009 عميل /api/v1).

## الأثر على الاختبار (Testing Impact)

Contract Testing طبقة معلنة (BE-014) — تفعيلها بقرار الفحص.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-006](../engineering/development-environment/backend/drf-environment-specification.md).
