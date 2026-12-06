# تصميم تنسيق بدء التشغيل — Startup Orchestration Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تنسيق الإقلاع (LDW-005 — الخرج LDW-D05 · §8) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق تسلسل الإقلاع ومتطلباته (§8) — بالحرفية: **"يجب تعديل الترتيب النهائي وفق الاعتماديات الفعلية للتطبيق"** — بجسد إقلاع قائم ثلاثي الخطوات.

## النطاق

التسلسل الثماني · المتطلبات السبعة · الجسد.

## التفاصيل التقنية

### 1) تسلسل الإقلاع (§8.1 — الثماني حرفياً)

Developer Command → Environment Check → Configuration Check → Database Availability → Backend Startup → **Backend Readiness** → Frontend Startup → Development Ready — والحرفية الحاكمة: الترتيب النهائي وفق الاعتماديات الفعلية — والجسد يطبق نمطاً مشابهاً بdev-up.ps1: **[1/3] تشغيل خدمات البنية التحتية (PostgreSQL + Redis) → [2/3] تطبيق ترحيلات قاعدة البيانات → [3/3] تشغيل خوادم التطوير عبر Turborepo** (تعليقات الخطوات الحرفية).

### 2) متطلبات الإقلاع (§8.2 — السبعة حرفياً) مقابل الجسد

| المتطلب | الجسد |
|---|---|
| عدم تشغيل الخدمة إن غابت متطلباتها | setup-dev يفحص الأدوات سلفاً + depends_on service_healthy للحواف |
| عرض سبب فشل التشغيل | `$ErrorActionPreference = "Stop"` + رسائل عربية موجهة |
| تجنب نسخ متعددة غير مقصودة | أمر compose الموحد (up -d idempotent) |
| تجنب تعارض المنافذ | المنافذ الأربعة المعلنة — سجل LDW-012 |
| Readiness لا بدء العملية فقط | healthchecks ×2 (pg_isready · redis ping) قبل الحواف |
| Retry محدود ومدروس | retries ×10 بفحوص compose القائمة — النمط |
| فشل اختيارية ≠ فشل البيئة | تصنيف 11.1.6 (Optional لا يوقف Minimal) |

### 3) الاستراتيجية المستهدفة

النمط القائم (بنية تحتية → تهيئة → تطبيق) معيار التسلسل المعمم — والامتداد (dev:start الموحد بفحصي البيئة والتكوين سلفاً وفحوص readiness) بقرار ADR-11188 — والجسد يبقى كما هو (§24: لا سكربتات جديدة ولا تشغيل).

## الاعتماديات

[service-readiness-specification.md](service-readiness-specification.md) — LDW-006 · [../containers/health-check-specification.md](../containers/health-check-specification.md) — CON-010 · قرار ADR-11188.

## معايير القبول

AC-05 (تحديد Startup Sequence) — الثماني والسبعة والجسد الثلاثي.

## المراجع

- [../../../../scripts/development/dev-up.ps1](../../../../scripts/development/dev-up.ps1) — الجسد الحرفي · [../local-services/lifecycle-specification.md](../local-services/lifecycle-specification.md) — LS-011.
