# مواصفة أمن الـBackend — Backend Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أمن الـBackend (BE-016 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق متطلبات أمن بيئة Backend (§18) — **المبدأ الحاكم حرفياً: "Backend هو مصدر الحقيقة النهائية للصلاحيات. لا يجوز الاعتماد على Frontend لإثبات أن المستخدم يملك صلاحية تنفيذ عملية حكومية حساسة"** — وهو متمم حرفية FE-014 ("Frontend Access Control لا يحل محل Backend Authorization" — المرحلة 11.1.3).

## النطاق

المتطلبات الاثنا عشر — بجرد فعلي — دون تنفيذ مصادقة كاملة (رهان IAM المعلن) ولا تعديل تكوين (§25).

## التفاصيل التقنية

### 1) المتطلبات الاثنا عشر — الدليل الفعلي

| المتطلب | الدليل |
|---|---|
| Secure Configuration | production.py (DEBUG=False · SSL · HSTS · nosniff) + Secure Defaults |
| Authentication | SessionAuthentication مفعلة — JWT بمرحلة IAM (تعليق base.py الحرفي) |
| Authorization | DEFAULT_PERMISSION_CLASSES=IsAuthenticated — **الإغلاق الافتراضي** |
| Role-Based Access Control | presentation/api/permissions.py (نقطة التوسعة) + أدوار المنصة (REP-002) |
| Input Validation | Serializers بpresentation + validators بdomain (password_policy) |
| SQL Injection Prevention | Django ORM حصراً — صفر SQL خام (فحص آلي مستمر: raw SQL 0) |
| CSRF Protection | CsrfViewMiddleware + DJANGO_CSRF_TRUSTED_ORIGINS |
| CORS Policy | إعداد مركزي مستقبلاً — Frontend نفس الأصل حالياً (Session) |
| Rate Limiting | Throttling بDRF (معطل بالاختبار حصراً — testing.py) |
| Secure Session Management | SESSION_COOKIE_SECURE بالإنتاج + كوكي HTTPS حصراً |
| Audit Logging | modules/audit_governance (معلنة) + سجلات JSON بمعرف الطلب |
| Dependency Security | النطاقات المعلنة + فحص الثغرات معلق بقرار (فجوة CI المسجلة) |

### 2) تعزيزات production.py القائمة

SECURE_SSL_REDIRECT=True · SESSION_COOKIE_SECURE=True · CSRF_COOKIE_SECURE=True · SECURE_HSTS_SECONDS=31536000 · SECURE_HSTS_INCLUDE_SUBDOMAINS=True · SECURE_CONTENT_TYPE_NOSNIFF=True · ALLOWED_HOSTS من البيئة حصراً — **Configuration Changes: NOT AUTHORIZED** (يُوثق كما هو).

### 3) الحدود

المصادقة الكاملة (JWT/كوكي/جلسات مستقرة) رهان مرحلة IAM — والمبدأ الحاكم أعلاه قيد مستمر لكل مرحلة قادمة.

## الاعتماديات

[secrets-management-policy.md](secrets-management-policy.md) · [../frontend/frontend-security-specification.md](../frontend/frontend-security-specification.md) (FE-014 — المتمم الحرفي) · قراري ADR-1378/1375.

## معايير القبول

AC-17 (متطلبات الأمن موثقة) — الاثنا عشر بالمبدأ الحاكم بجرد فعلي.

## المراجع

- [logging-specification.md](logging-specification.md) — BE-013 · [backend-readiness-report.md](backend-readiness-report.md) — BE-020.
