# ADR-111316: ملاحظة التكامل (Integration Observability)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111316 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§21.1: **"يجب أن تسمح بيئة الاختبار بفهم ما حدث أثناء التكامل"** — والقدرات التسعة (Request/Response Logs · Correlation IDs · Trace IDs · Mock Scenario Identification · Test Execution IDs · Failure Details · Service Health · Timing) — والمحظورة الستة (§21.2) والحرفية الحاكمة: **"يجب إخفاء أو تنقيح البيانات الحساسة قبل إنشاء التقارير أو حفظ Artifacts"** — والجسد: نتائج pytest/vitest النصية + السجلات النظيفة (LDW-008 سلفاً) — و§27.

## بيان المشكلة (Problem)

أي تشخيص تكامل يُعتمد بلا تسريب؟

## محددات القرار (Decision Drivers)

الحرفية (التنقيح قبل التقارير) · القدرات التسعة · المحظورة الستة (Passwords · Tokens · Keys · Personal Data · Payment Credentials · Government Information) · سلاسل LDW-008 · §27.

## البدائل (Options)

1. **سجلات كاملة غير منقحة** — مرفوض: المحظورة الستة والحرفية صريحتان.
2. **بلا تشخيص** — مرفوض: "فهم ما حدث أثناء التكامل" مطلب صريح — وFailure Details سلفاً.
3. **Dashboard غني فوراً** — مرفوض: سلف CQ-012 (بلا Dashboard — بقرار) — الجسر النصي معتمد.

## القرار المقترح (Proposed Decision)

تشخيص **التكامل-المنقّح-المرتَّب**: القدرات التسعة إطار قبول بيئة التكامل — والتنقيح قبل التقارير/Artifacts قيد مطلق — وCorrelation/Trace IDs نمط سلاسل الملاحظة السلفية (observability الحي) — وMock Scenario Identification يوثق حدود المحاكاة (§28 حرفياً) — والبناء بقرار معتمد — التفصيل: [D-111317](../engineering/development-environment/testing/integration/integration-diagnostics-specification.md).

## العواقب (Consequences)

إيجابية: فهم كامل بلا تسريب — الحدود موثقة. سلبية: بلا بنية تشخيص غنية — الجسر نصي معتمد.

## المخاطر (Risks)

Hidden Mock Failures (§26) — Failure Details والتوثيق الحرفي يعالجان.

## الأثر الأمني (Security Impact)

جوهر القرار — المحظورة الستة والتنقيح المطلق.

## الأثر التشغيلي (Operational Impact)

السجلات النظيفة القائمة نمطاً — أي توسع بقرار.

## الأثر على الاختبار (Testing Impact)

نتائج pytest الحية نمط Evidence — الامتداد فوقها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111317](../engineering/development-environment/testing/integration/integration-diagnostics-specification.md).
