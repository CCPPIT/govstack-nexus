# خطة التحقق بعد النشر — Post-Deployment Verification Plan

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التحقق بعد النشر (D-111515 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111515 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق الفحوص بعد النشر (§19) — والحرفية الحاكمة: **"نجاح Deployment لا يعني بالضرورة أن التطبيق يعمل بصورة صحيحة"** — بجرد فعلي.

## النطاق

الفئات التسع · الـSmoke Tests الخمسة · الحرفيات.

## التفاصيل التقنية

### 1) فئات التحقق (§19.2 — التسعة)

| Category | Verification |
|---|---|
| Availability | هل الخدمة متاحة؟ |
| Health | هل التطبيق سليم؟ |
| API | هل واجهات API تستجيب؟ |
| Database | هل الاتصال سليم؟ |
| Authentication | هل تسجيل الدخول يعمل؟ |
| Authorization | هل الصلاحيات صحيحة؟ |
| Workflows | هل العمليات الأساسية تعمل؟ |
| Performance | هل الأداء ضمن الحدود المعتمدة؟ |
| Security | هل توجد مؤشرات فشل أمني؟ |

— **والجسد الحي نمطاً**: Health Endpoint منفذ فعلاً (health/live — سلف الملاحظة — test_observability حي) — والبقية بعد أول نشر (§28).

### 2) الـSmoke Tests (§19.3 — الخمسة) والحرفيات الحاكمة

Health Endpoint · Authentication Availability · Public Catalog Availability · Product Details Retrieval · Critical API Response — **والحرفيات الحاكمة: "يجب استخدام حسابات وبيانات اختبار مخصصة، وعدم استخدام بيانات مستخدمين حقيقيين في Smoke Tests"** — متسقة حرفياً مع قاعدة Test Accounts السلفية (§5.4 — D-111203) ومنع بيانات المواطنين (§10.4 — D-111506) — وPerformance "ضمن الحدود المعتمدة" اتساقاً مع السلف (بلا أرقام قبل Baseline — D-111211).

### 3) الجسد

صفر نشر فعلي (§28 — النشر محظور) — والفئات التسع إطار قبول أول نشر (Stage 3/4 — §30) — والصلة بE2E الحرجة (D-111407) وCD-012 (Operational Validation).

## الاعتماديات

[deployment-architecture.md](deployment-architecture.md) — D-111508 · [release-observability.md](release-observability.md) — D-111516 · قرار ADR-111517.

## معايير القبول

AC-18 (توثيق Post-Deployment Verification) — التسعة والخمسة بالحرفيات الحاكمة.

## المراجع

- [../testing/automation/e2e-testing-strategy.md](../testing/automation/e2e-testing-strategy.md) — الرحلات · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111517.
