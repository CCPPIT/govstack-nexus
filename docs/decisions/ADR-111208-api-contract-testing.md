# ADR-111208: اختبار عقود API (API Contract Testing)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111208 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§8.2 الحوامات الخمسة والمرشحون الأربعة (OpenAPI Schema Validation · Schemathesis · Pact Optional · Prism) والحرفية: **"يجب تحديد متى يكون اختبار OpenAPI كافياً ومتى نحتاج Consumer-Driven Contract Testing"** — والجسد: عقود api-v1.yaml قائمة فعلاً (integrations/contracts + conformance سلفاً) + shared-types + test_observability حي — وSchemathesis/Pact غير مثبتة (§27).

## بيان المشكلة (Problem)

أي استراتيجية عقود تُعتمد ومتى يكفي OpenAPI؟

## محددات القرار (Decision Drivers)

الحرفية (التمايز الموثق) · الحوامات الخمسة · الجسد (عقود قائمة) · §27.

## البدائل (Options)

1. **Pact فوراً (Consumer-Driven)** — مرفوض: Optional حرفياً + بلا مستهلكين خارجيين فعليين — §27.
2. **بلا عقود آلية** — مرفوض: العقود قائمة والتحقق الآلي امتداد طبيعي.
3. **عقود متعددة متنافرة** — مرفوض: مصدر الحقيقة واحد (api-v1.yaml) — التشتت يعارض.

## القرار المقترح (Proposed Decision)

استراتيجية **OpenAPI-أولاً**: اختبار OpenAPI Schema كافياً للعقود الداخلية (Frontend ↔ Backend — الحوام المانفذ فعلاً) — وConsumer-Driven (Pact) عند تعدد مستهلكين خارجيين حقيقيين بقرار معتمد مستقل — والتحقق الآلي (Schemathesis نمطاً) بقرار — ومصدر الحقيقة: العقود المعتمدة حصراً — التفصيل: [D-111206](../engineering/development-environment/testing/api-contract-testing-specification.md).

## العواقب (Consequences)

إيجابية: بلا بنية Pact زائدة — العقود القائمة معتمدة نمطاً. سلبية: بلا تحقق آلي الآن — الأداة بقرار.

## المخاطر (Risks)

ثقة زائفة بالتكامل (شبيه Excessive Mocking §26) — العقود الحقيقية + احتفاظ بتكامل محدود (§9.3).

## الأثر الأمني (Security Impact)

Authentication/Authorization بمجالات API (§8.1) — والرفض من Backend (D-111209).

## الأثر التشغيلي (Operational Impact)

contracts القائمة كما هي — الأداة بقرار.

## الأثر على الاختبار (Testing Impact)

test_observability الحي نمط L4 — الامتداد فوقه.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111206](../engineering/development-environment/testing/api-contract-testing-specification.md).
