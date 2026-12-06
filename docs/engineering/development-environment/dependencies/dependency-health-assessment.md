# تقييم صحة الاعتماديات — Dependency Health Assessment

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الصحة (DEP-013 — الخرج DEP-D13 · §15) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق التقييم المستمر لجودة الاعتماديات (§15) — المؤشرات التسعة والتصنيف الخماسي — بالحرفية: **"لا يكفي عدد النجوم أو Downloads للحكم على موثوقية المكتبة"** — بجرد فعلي.

## النطاق

المؤشرات · التصنيف · التطبيق.

## التفاصيل التقنية

### 1) مؤشرات الصحة (§15.1 — التسعة)

Maintenance Activity (نشاط الصيانة) · Release Frequency (تواتر الإصدارات) · Open Issues (المشكلات المفتوحة) · Security Advisories (التنبيهات الأمنية) · Compatibility (التوافق) · Documentation (جودة التوثيق) · Community Support (الدعم المجتمعي) · Deprecation Status (حالة الإيقاف) · Ownership (الجهة المسؤولة) — والحرفية الحاكمة: **"لا يكفي عدد النجوم أو Downloads للحكم على موثوقية المكتبة"** — قيد تقييم دائم.

### 2) تصنيف المخاطر (§15.2 — الخماسي)

Critical Dependency · High-Risk Dependency · Standard Dependency · Low-Risk Dependency · Optional Dependency — والحرفية: **"ويجب أن يأخذ التصنيف في الاعتبار أثر تعطل المكتبة على وظائف المنصة"** — والتصنيف الواقعي للجسد: Django وNext.js وReact وpnpm (Critical — تعطلها يوقف المنصة) · psycopg/celery (High-Risk — مسارات حيوية) · turbo/prettier (Standard — أدوات) — والتصنيف الرسمي بقرار يوثق بالسجل (DEP-016).

### 3) التطبيق المستمر

المؤشرات التسعة معيار كل مراجعة دورية (§14.3 قاعدة 1) — وAbandoned Package (Medium/High — §25) — Maintenance Assessment يعالج (الفئة 6 ب§14.1: Risk Review) — والتصنيف يحدد مستوى مراجعة التحديث (§7.2 الحوكمة الفئوية).

## الاعتماديات

[dependency-update-policy.md](dependency-update-policy.md) — DEP-012 · [dependency-approval-checklist.md](dependency-approval-checklist.md) — DEP-007 (المعيار Maintenance) · قرار ADR-11212.

## معايير القبول

AC-05 تقاطع (الحوكمة الفئوية) · AC-11 تقاطع (Deprecated/Abandoned).

## المراجع

- [dependency-inventory-specification.md](dependency-inventory-specification.md) — DEP-016 · [dependency-readiness-report.md](dependency-readiness-report.md) — Abandoned Package.
