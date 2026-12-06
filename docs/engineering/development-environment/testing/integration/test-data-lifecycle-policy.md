# سياسة دورة حياة بيانات الاختبار — Test Data Lifecycle Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | دورة حياة البيانات (D-111316 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111316 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق إدارة دورة حياة بيانات الاختبار (§19) — **"يجب إدارة دورة حياة بيانات الاختبار"** — بجرد فعلي.

## النطاق

الدورة الثمانية · المراحل والمسؤوليات · سياسة الاحتفاظ.

## التفاصيل التقنية

### 1) دورة الحياة (§19 — الثمانية)

Define Test Scenario → Generate Synthetic Data → Validate Data → Load into Test Environment → Execute Tests → Collect Evidence → Cleanup Test Data → Environment Reset — والمراحل الثمانية بالمسؤوليات (§19.1): Definition (تحديد المطلوب) · Generation (التوليد) · Validation (التحقق) · Loading (الإدخال) · Execution (الاستخدام) · Reporting (تسجيل النتائج) · Cleanup (حذف المؤقتة) · Reset (إعادة البيئة).

### 2) سياسة الاحتفاظ (§19.2 — الخمسة)

Temporary Test Data: **"تحذف بعد الاختبار أو Session"** · CI Artifacts: **"تحتفظ بها المدة المعتمدة"** · Failure Evidence: **"تحتفظ بها وفق سياسة التشخيص"** · Performance Datasets: **"تخضع لإدارة مستقلة"** · Synthetic Reference Data: **"يمكن إعادة توليدها"** — والحرفية الحاكمة: **"يجب عدم الاحتفاظ ببيانات حساسة داخل Test Artifacts"** — والقرار ADR-111315.

### 3) الاتساق السلفي والجسد

Cleanup حصراً على قواعد الاختبار (المطلقة §7.3 — D-111208) وReset الجذري الحي (:memory: تُحذف مع كل جلسة — Reset منفذ فعلاً نمطاً) وEvidence إلزامية (§28 سلف D-111213) — وصفر بيانات اختبار موجودة (فحص آلي — §27: توليد بيانات فعلية وتشغيل Seeding محظور) — والدورة إطار التشغيل المستقبلي حصراً.

## الاعتماديات

[test-isolation-policy.md](../test-isolation-policy.md) — D-111208 (المطلقة) · [test-reporting-specification.md](../test-reporting-specification.md) — D-111213 (Evidence) · [synthetic-data-specification.md](synthetic-data-specification.md) — D-111302 · قرار ADR-111315.

## معايير القبول

AC-17 (تحديد Data Lifecycle and Cleanup) — الدورة الثمانية والRetention الخمسة بالحرفية.

## المراجع

- [database-seeding-policy.md](database-seeding-policy.md) — D-111304 (Safe Cleanup) · [phase-readiness-report.md](phase-readiness-report.md) — Excessive Test Data (§26) · قرار ADR-111315.
