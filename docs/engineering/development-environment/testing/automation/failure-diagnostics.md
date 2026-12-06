# مواصفة تشخيص الأخطاء — Failure Diagnostics Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تشخيص الأخطاء (D-111411 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111411 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق أدلة الفشل الكافية (§14) — **"عند فشل أي اختبار، يجب أن يحصل المطور على أدلة كافية لتحديد سبب الفشل"** — بجرد فعلي.

## النطاق

الأدلة الثلاثية · التصنيف السباعي · الحرفية الحاكمة.

## التفاصيل التقنية

### 1) الأدلة المطلوبة (§14.2 — الثلاثية)

**Backend**: Stack Traces · Application Logs · Database Error Details · Request/Response Evidence · Test Data Context · **Frontend**: Browser Console Logs · Failed Assertions · Screenshots · Video Recording عند الحاجة · Playwright Trace · **Integration**: Service Logs · Mock Request History · API Response Details · Database State Diagnostics — **والجسد الحي**: pytest الحي بالتفصيل عند الفشل (--tb نمطاً) والسجلات النظيفة (LDW-008 سلفاً) — وأدلة E2E بقرار ADR-111204 (Trace/Screenshot من الموثوقية الثمانية سلفاً).

### 2) تصنيف الفشل (§14.3 — السبعة)

| Category | Example | Recommended Action |
|---|---|---|
| Code Defect | خطأ في منطق العمل | Fix Code |
| Test Defect | اختبار غير صحيح | Fix Test |
| Environment Failure | خدمة اختبار متوقفة | Repair Environment |
| Dependency Failure | حزمة غير متوافقة | Dependency Review |
| Contract Failure | API Schema Mismatch | Contract Review |
| Flaky Failure | نتيجة غير مستقرة | Investigate |
| Infrastructure Failure | CI Runner Issue | Infrastructure Review |

### 3) الحرفية الحاكمة

**"يجب تصنيف الأخطاء قبل اتخاذ قرار بإعادة تشغيل الاختبار؛ لأن إعادة التشغيل المتكررة قد تخفي مشكلات حقيقية"** — متسقة حرفياً مع سلف التصنيف السباعي (§18.2 — D-111213) وحرفية الإعادة ("ليست بديلاً عن الإصلاح" — D-111214) — **لا flip — التصنيف السلفي تُمد بالأفعال الموصى بها (Recommended Action)**.

## الاعتماديات

[test-reporting-standard.md](test-reporting-standard.md) — D-111410 · [flaky-governance.md](flaky-governance.md) — D-111412 · قرار ADR-111412.

## معايير القبول

AC-13 (تحديد Failure Diagnostics) — الثلاثية والسبع والحرفية.

## المراجع

- [test-reporting-specification.md](../test-reporting-specification.md) — التصنيف السلفي · [acceptance-report.md](acceptance-report.md) — §25 · قرار ADR-111412.
