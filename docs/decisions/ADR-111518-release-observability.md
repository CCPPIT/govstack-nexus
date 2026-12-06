# ADR-111518: مراقبة الإصدارات (Release Observability)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111518 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§20.1: **"يجب ربط كل Release بإشارات تشغيلية تساعد على اكتشاف المشاكل"** — والإشارات الثلاثية (Metrics الخمسة · Logs الأربعة · Traces الثلاثة) والارتباط (§20.2 — **"يجب أن يكون ممكناً معرفة الإصدار المسؤول عن مشكلة تشغيلية معينة"** عبر Release ID · Build ID · Commit SHA · Artifact Digest · Deployment Timestamp) — **والجسد الحي**: السجلات النظيفة (LDW-008) والobservability الحي (test_observability) وبنية monitoring بالجرد — والمنصة المتكاملة (OpenTelemetry-Compatible Stack) بقرارها (§21 — PENDING).

## بيان المشكلة (Problem)

أي مراقبة إصدارات تُعتمد بلا ارتباط؟

## محددات القرار (Decision Drivers)

الإشارات الثلاثية · الارتباط الخماسي (CD-009) · الجسد الحي (السجلات والملاحظة) · سلاسل الملاحظة السلفية.

## البدائل (Options)

1. **نشر بلا إشارات** — مرفوض: "Deployment Without Monitoring" (§27) — والإشارات مطلب صريح.
2. **مشكلة بلا إصدار مسؤول** — مرفوض: §20.2 حرفياً ("يجب أن يكون ممكناً معرفة الإصدار المسؤول").
3. **منصة متكاملة فوراً** — مرفوض: بقرارها (PENDING — §21) — والجسر الحي نمطاً.

## القرار المقترح (Proposed Decision)

مراقبة **الإصدارات-المربوطة-بالحقول**: الإشارات الثلاثية إطار كل Release — والارتباط الخماسي حقول إلزامية (متسقة مع هوية الـArtifact وبيانات الإصدار) — والجسر الحي (السجلات النظيفة + observability الحي) معتمداً نمطاً حتى المنصة المتكاملة — وCorrelation/Trace IDs سلفاً — التفصيل: [D-111516](../engineering/development-environment/cicd/release-observability.md).

## العواقب (Consequences)

إيجابية: كل مشكلة تشغيلية تُسند لإصدارها — لا غموض. سلبية: بلا منصة متكاملة — بقرارها.

## المخاطر (Risks)

Deployment Without Monitoring (§27) — الإشارات والارتباط تعالجان حرفياً.

## الأثر الأمني (Security Impact)

Security Events ضمن Logs — بلا حساسات (التنقيح سلفاً).

## الأثر التشغيلي (Operational Impact)

السجلات الحية كما هي — المنصة بقرار معتمد.

## الأثر على الاختبار (Testing Impact)

Deployment Failure Rate مؤشر — والSmoke يربط النتائج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111516](../engineering/development-environment/cicd/release-observability.md).
