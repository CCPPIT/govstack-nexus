# مواصفة أمن قاعدة البيانات — Database Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الأمن (DBE-015 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق متطلبات الأمن العشرة (§17) — والحرفية الحاكمة: **"يجب تقييم SSL/TLS وفق بيئة التشغيل، وعدم افتراض أن اتصال التطوير المحلي يحتاج نفس إعدادات الإنتاج"** — دون تعديل تكوين (§25).

## النطاق

المتطلبات العشرة — بجرد فعلي.

## التفاصيل التقنية

### 1) المتطلبات العشرة — الدليل الفعلي

| المتطلب | الدليل |
|---|---|
| Least Privilege | nexus_dev دور تطبيق عادي (لا superuser) — التصميم الكامل بقرار ADR-1386 |
| Secure Authentication | كلمة مرور من البيئة + إلزامية الإنتاج — بدائل (cert/scram) بقرار |
| Credential Protection | .gitignore + صفر أسرار بالكود (فحص آلي) + إلزامية production |
| Network Access Restrictions | داخل شبكة compose (backend/celery عبر اسم الخدمة) — المنفذ 5432 معلن للمضيف للتطوير |
| Encryption in Transit | **محلياً بلا SSL** (وفق الحرفية أعلاه) — الإنتاج بقرار ADR-1398 |
| Backup Protection | لا نسخ الآن — التشفير والوصول بقرار ADR-1392 |
| Audit Logging | سجلات JSON بمعرف الطلب (BE-013) + audit_governance وحدة معلنة |
| Patch Management | postgres:16-alpine إصدار معلن — سياسة التحديث بقرار ADR-1380 |
| Database Access Monitoring | healthchecks قائمة + المراقبة الكاملة بقرار ADR-1395 |
| Sensitive Data Protection | حرفية §15 الخمسي الممنوع تسجيله + طبقة persistence حصراً |

### 2) تعزيزات القائمة

init.sql التهيئة (pg_trgm + unaccent — "إعدادات موصى بها للتطوير فقط") · حجم دائم nexus_pgdata · healthcheck pg_isready · إعادة تشغيل تلقائية — جميعها قائمة وتوثق كما هي (§25).

### 3) الحدود

لا تعديل compose أو init.sql أو صلاحيات (§25) · لا Firewall ولا منافذ (§19 حرفياً: "لا يتم تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة").

## الاعتماديات

[access-control-specification.md](access-control-specification.md) · [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 · قراري ADR-1394/1398.

## معايير القبول

AC-17 (متطلبات الأمن معرفة) — العشرة بالحرفية — تخفيف Credential Exposure (**Critical**) وUncontrolled Database Access (**Critical**).

## المراجع

- [../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010 · [monitoring-specification.md](monitoring-specification.md) — DBE-016.
