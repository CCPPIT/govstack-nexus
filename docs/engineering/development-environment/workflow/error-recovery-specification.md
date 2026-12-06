# مواصفة استرداد الأخطاء — Error Recovery Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الاسترداد (LDW-009 — الخرج LDW-D09 · §13) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق إجراءات معالجة الأعطال (§13) — بالمبادئ الستة الحاكمة التي تحمي البيانات والموارد من التنظيف غير المقصود — بمحاذاة سلاسل الحماية السابقة.

## النطاق

جدول الاعطال الثماني · المبادئ الستة · الربط بالسلاسل.

## التفاصيل التقنية

### 1) جدول الاعطال واسترداده (§13 — الثماني حرفياً)

Frontend Startup Failure → Inspect Frontend Logs · Backend Startup Failure → Inspect Runtime and Settings · Database Unavailable → Verify Database Service · Port Conflict → Identify Conflicting Process · Missing Dependency → Validate Lockfile and Installation · Container Failure → Inspect Container State and Logs · Invalid Configuration → Validate Environment Variables · **Failed Migration → Inspect Migration State Before Action** (متسق مع حوكمة DBE-011).

### 2) مبادئ الاسترداد (§13.1 — الستة الحرفية)

1. **لا تحذف بيانات قاعدة البيانات عند حدوث خطأ تشغيل.**
2. **لا تستخدم أوامر التنظيف الشامل تلقائياً.**
3. **لا تنفذ Database Reset دون موافقة.**
4. **لا تحذف Volumes تلقائياً.**
5. **لا تعدّل إعدادات النظام لإصلاح مشكلة دون مراجعة.**
6. **يجب حفظ تفاصيل الخطأ قبل محاولة الإصلاح.**

والتقاطع الحاكم: القاعدة الحرجة ل11.1.7 ("حذف Container لا ينبغي أن يؤدي تلقائياً إلى حذف بيانات PostgreSQL") وتحذير `down -v` (§18) — مبادئ واحدة موزعة على المراحل.

### 3) الربط بالسلاسل

الحماية الثلاثية: DBE-012/013 (النسخ والاستعادة قبل أي حذف) · D-50 (11.1.6 — حدود الحذف) · D-51 (11.1.7 — لا تعديل) — وهذا القرار (ADR-11197 — Proposed) يعممها على سير التطوير اليومي: الاسترداد تدرجي (Logs → State → Validation) قبل أي عملية تدميرية — وكل تدمير ببوابة موافقة (§15.3 المستويات).

### 4) الحدود

بلا سكربتات استرداد جديدة الآن (§24) — الإجراءات موثقة يدوياً بالدليل — وأتمتتها بقرار تنفيذ معتمد.

## الاعتماديات

[shutdown-cleanup-design.md](shutdown-cleanup-design.md) — LDW-010 · [../database/backup-policy.md](../database/backup-policy.md) و[restore-policy.md](../database/restore-policy.md) — DBE-012/013 · [../database/migration-governance.md](../database/migration-governance.md) — DBE-011 · قرار ADR-11197.

## معايير القبول

AC-10 (تحديد Error Recovery) — الثماني والمبادئ الستة الحرفية.

## المراجع

- [logging-diagnostics-design.md](logging-diagnostics-design.md) — LDW-008 · [../containers/volume-persistence-design.md](../containers/volume-persistence-design.md) — CON-007.
