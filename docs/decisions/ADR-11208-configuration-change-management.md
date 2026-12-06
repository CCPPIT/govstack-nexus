# ADR-11208: إدارة تغييرات التكوين (Configuration Change Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11208 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§16 التكوين "تغييرات هندسية قابلة للمراجعة والتدقيق" والدورة الثمانية (Request → Impact Analysis → Security Review → Approval → Update → Validation → Audit Record → Rollback) والمتطلبات السبعة والقاعدة: **"لا يجب أن يؤدي تغيير Configuration إلى تعديل غير مقصود في بيئات أخرى"** — والجسد: settings منفصلة + قوالب ×3 + مجموعات مستقلة (عزل بنيوي للفشل) + درس سلاسل ADR (لا انتقال حالة بلا بوابة) — وUnauthorized Changes (High) — و§24.

## بيان المشكلة (Problem)

أي حوكمة تغيير تُعتمد للتغييرات الهندسية؟

## محددات القرار (Decision Drivers)

الدورة الثمانية · السبعة · القاعدة العابرة · High الحرفي · §24 (لا تغييرات الآن أصلاً).

## البدائل (Options)

1. **تغييرات حرة (تعديل مباشر)** — مرفوض: "هندسية قابلة للمراجعة والتدقيق" حرفياً.
2. **أتمتة نشر تغييرات عبر البيئات** — مرفوض: القاعدة العابرة — "غير مقصود" ممنوع.
3. **بلا حوكمة** — مرفوض: الدورة صريحة — High معالجه.

## القرار المقترح (Proposed Decision)

حوكمة **الدورة-الثمانية**: كل تغيير تكوين يمر بالمراحل الثمانية — والمتطلبات السبعة سجلاته (السبب · البيئة · المسؤول · الأمن · التحقق · النتيجة · Rollback) — والتعديل بحدود بيئته (العزل البنيوي القائم) — والتدقيق بالسجلات (ADRs + السجل المركزي) — والأتمتة بقرار — والتغيير الآن: لا شيء (NOT AUTHORIZED — §24) — التفصيل: [CFG-012](../engineering/development-environment/configuration/configuration-change-management.md).

## العواقب (Consequences)

إيجابية: مسار تدقيق كامل قابل للتتبع. سلبية: مسار أطول للتغيير — مقصود هندسياً.

## المخاطر (Risks)

Unauthorized Changes (High — §23) — Approval and Audit تعالج حرفياً.

## الأثر الأمني (Security Impact)

مرحلة Security Review إلزامية قبل أي تحديث.

## الأثر التشغيلي (Operational Impact)

السجل المركزي نمط التدقيق — Rollback بحفظ الحالة.

## الأثر على الاختبار (Testing Impact)

تغيير تكوين لا يعدل الحزمة العازلة دون قرار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-012](../engineering/development-environment/configuration/configuration-change-management.md).
