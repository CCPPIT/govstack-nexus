# ADR-1344: استراتيجية إدارة النماذج (Form Management Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1344 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§4 مرشحان: **React Hook Form (Form State)** و**Zod (Runtime Schema Validation)** — **ولا أحدهما مثبت** — وقاعدة العزل: "لا يتم إضافة State Management Library دون حاجة فعلية" — وvalidation namespace قائمة بi18n (رسائل التحقق).

## بيان المشكلة (Problem)

متى يُعتمد ثنائي النماذج والتحقق (RHF+Zod) وكيف يلائم الأنواع الصارمة؟

## محددات القرار (Decision Drivers)

الحاجة-القائدة (لا نماذج فعلية منفذة — §24 لا Authentication) · validation namespace القائمة · Type Safety (§9.1) · §24.

## البدائل (Alternatives)

1. **تثبيت RHF+Zod الآن** — مرفوض: بلا نموذج فعلي — حرفية "دون حاجة فعلية".
2. **Formik/أخرى** — مرفوض: خارج المرشحين §4 وبتقادم نسبي.
3. **تحقق يدوي لكل نموذج** — مرفوض: يكسر Runtime Validation (§9.1) وConsistency.

## القرار المقترح (Proposed Decision)

استراتيجية **النموذج-القائد**: عند أول نموذج فعلي معتمد (تسجيل الدخول مثلاً بمرحلة IAM) يُعتمد الثنائي المرشح §4 (RHF للحالة + Zod للمخططات) ببوابة §9.3 — مخططات Zod تتقاسم مكانها مع أنواع العقد المولدة (ADR-1341) — ورسائل التحقق عبر validation namespace حصراً (لا نص صلب) — التفصيل: [FE-001](../engineering/development-environment/frontend/frontend-architecture-specification.md).

## العواقب (Consequences)

إيجابية: لا حمل بلا نماذج — رسائل التحقق جاهزة مركزياً. سلبية: بلا طبقة نماذج الآن — أول نموذج يمتثل القرار.

## المخاطر (Risks)

Poor Type Safety (High) — Zod + strict يعالجان عند الاعتماد.

## الأثر الأمني (Security Impact)

التحقق المزدوج (عميل+خلفية) — "Frontend Access Control لا يحل محل Backend Authorization" حرفياً.

## الأثر التشغيلي (Operational Impact)

Accessible Form Labels (§10.3) معيار ثنائي النماذج.

## الأثر على الاختبار (Testing Impact)

اختبارات النماذج بقرار ADR-1345 — سيناريوهات API Failure States ضمنها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-001](../engineering/development-environment/frontend/frontend-architecture-specification.md).
