# مواصفة تشخيص التكامل — Integration Diagnostics Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تشخيص التكامل (D-111317 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111317 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق قابلية فهم ما حدث أثناء التكامل (§21) — **"يجب أن تسمح بيئة الاختبار بفهم ما حدث أثناء التكامل"** — بجرد فعلي.

## النطاق

القدرات التسعة · الحماية من البيانات الحساسة · الحوكمة الحرفية.

## التفاصيل التقنية

### 1) قدرات التشخيص (§21.1 — التسعة)

Request Logs · Response Logs · Correlation IDs · Trace IDs · Mock Scenario Identification · Test Execution IDs · Failure Details · Service Health Status · Timing Information — والاتساق: Correlation/Trace IDs نمط سلاسل الملاحظة السلفية (observability حي — test_observability من اختبارات الوحدة الحية) وFailure Details نمط التصنيف السبعة (D-111213 سلفاً).

### 2) حماية البيانات الحساسة (§21.2 — الستة المحظورة)

يجب ألا تتضمن سجلات الاختبار: **Passwords · Access Tokens · Private Keys · Real Personal Data · Payment Credentials · Sensitive Government Information** — والحرفية الحاكمة: **"يجب إخفاء أو تنقيح البيانات الحساسة قبل إنشاء التقارير أو حفظ Artifacts"** — متسقة مع سلاسل السجل النظيف (LDW-008) و"No secrets in repository" (§21 سلف D-111209) — وقرار ADR-111316.

### 3) الحوكمة الحرفية والجسد

**"يجب توثيق كل خدمة محاكية وربطها بعقد API أو مواصفة واضحة، مع تسجيل حدود المحاكاة وما لا تغطيه"** (§28 حرفياً — معيار توثيق كل Simulator مستقبلي: العقد + الحدود) — والجسد الحي: نتائج pytest النصية بالتفصيل (نمط الجسر المعتمد) وصفر Artifacts محاكاة (فحص آلي — §27) — والقدرات التسعة إطار قبول بيئة التكامل (D-111314).

## الاعتماديات

[test-reporting-specification.md](../test-reporting-specification.md) — D-111213 · [environment-configuration-policy.md](environment-configuration-policy.md) — D-111315 (عدم طباعة الأسرار) · [../workflow/logging-standards.md](../../workflow/logging-diagnostics-design.md) — LDW-008 · قرار ADR-111316.

## معايير القبول

AC-18 (تحديد Integration Diagnostics) — القدرات التسعة والمحظورة الستة والحوكمة الحرفية.

## المراجع

- [local-integration-environment.md](local-integration-environment.md) — D-111314 · [phase-readiness-report.md](phase-readiness-report.md) — Hidden Mock Failures (§26) · قرار ADR-111316.
