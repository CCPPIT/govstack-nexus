# مواصفة السجلات والرصد — Logging Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة السجلات والرصد (BE-013 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق متطلبات Logging وObservability (§15) — بجرد فعلي أغنى من المقترح (معرف الطلب قائم منذ PH10.5).

## النطاق

المدعوم الست + الممنوع الخمسي + سياسة الاحتفاظ المؤجلة — دون تعديل الإعدادات (§25).

## التفاصيل التقنية

### 1) المدعوم الست — الدليل الفعلي

| المتطلب | الدليل |
|---|---|
| Structured Logging | منسق JSON سطري: {"level","logger","message","request_id"} — "أساس التجميع الآلي" |
| Error Tracking | nexus_exception_handler الموحد + LOG_LEVEL من البيئة |
| Request Correlation IDs | **CorrelationIdMiddleware + RequestIdFilter** (shared/presentation/middleware.py — ContextVar) |
| Performance Monitoring | نقطة /api/health/ + tests/unit/api/test_observability.py حية |
| Health Checks | config/urls.py: api/health/ (health_check من shared) |
| Application Diagnostics | LOG_FORMAT=console/json (بيئة) + LOG_LEVEL=INFO الافتراضي |

### 2) الممنوع تسجيله (§15) — الخمسي الحرفي

Passwords · Access Tokens · Secret Keys · Sensitive Personal Data · Confidential Government Data — سياسة ملزمة لكل سجل مستقبلي — والمنسق الحالي بحقوله الأربعة المحدودة يمنع التسرب البنيوي.

### 3) الاحتفاظ والوصول

**"يجب تحديد سياسة الاحتفاظ بالسجلات وصلاحيات الوصول إليها في مراحل Security وOperations"** (حرفياً) — خارج نطاق 11.1 — قرار ADR-1375 (Logging Strategy — Pending) يوثق ما قائم دون حسمه.

## الاعتماديات

[configuration-specification.md](configuration-specification.md) · shared/presentation/middleware.py · قراري ADR-1375/1378.

## معايير القبول

AC-14 (متطلبات السجلات موثقة) — الست + الخمسي بجرد فعلي.

## المراجع

- [../backend-environment-specification.md](../backend-environment-specification.md) · [testing-specification.md](testing-specification.md) — مراقبة الاختبار.
