# مواصفة أساس الأمن (Security Baseline)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أساس أمن الـ Backend — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-10 |
| **الخرج المرتبط** | BE-010 — Security Baseline |
| **الإصدار / الحالة** | 1.0 — Proposed (مراجعة منفذة) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق أساسيات الأمن (§14) بحالتها الفعلية — مع الالتزام الصريح بـ **عدم اعتماد معمارية مصادقة نهائية بمعزل عن Phase 08 ومرحلة IAM** (§14 حرفياً).

## النطاق

- **يشمل:** مصفوفة المتطلبات الثلاثة عشر، إعدادات الأمن المنفذة، المؤجلات بوعي.
- **لا يشمل:** قرار RBAC أو نموذج الجلسات النهائي (D-18 قائم).

## التفاصيل التقنية

### 1) مصفوفة المتطلبات الثلاثة عشر (§14)

| المتطلب | الحالة | الدليل |
|---|---|---|
| Secure Configuration | ✅ | DEBUG=False افتراضياً · fail-fast إنتاج · لا أسرار بالكود (فحص آلي) |
| CSRF Strategy | ✅ جزئي | CsrfViewMiddleware مفعل؛ النمط النهائي مع اعتماد المصادقة (D-18) |
| CORS Policy | ✅ | القاعدة: بلا CORS الآن (Frontend نفس الأصل عبر proxy)؛ أي توسعة لاحقاً بقرار موثق واعتماد أصول صريحة |
| HTTPS Enforcement | ✅ | SECURE_SSL_REDIRECT + HSTS سنة + كوكي آمنة في production |
| Secure Headers | ✅ | nosniff · X-Frame DENY · HSTS subdomains (production) |
| Input Validation | ✅ | Serializers + Domain Validators مستقلة |
| SQL Injection Protection | ✅ | Django ORM حصراً — لا SQL خام إلا استثناء موثق بمعاملات مرتبطة |
| Authentication Integration Readiness | ✅ | DEFAULT IsAuthenticated (إغلاق افتراضي) + نقاط عامة تعلن AllowAny صراحة |
| Authorization Enforcement | ✅ مبدئي | permissions.py لكل وحدة؛ السياسات النهائية مع IAM |
| Rate Limiting Strategy | ✅ مبدئي | Throttling في الأساس (معطل في testing) — الأرقام مع مرحلة الأمن |
| Dependency Vulnerability Checks | ⏳ | آلي مؤجل (D-06 المتبقي — pip-audit)؛ مراجعة يدوية موثقة |
| Sensitive Data Protection | ✅ | لا أسرار بالسجلات (DOC-09) ولا بالكود (10.2) |
| Secure Error Handling | ✅ | لا Stack Traces للمستخدم (DOC-08) |

### 2) قيد الاعتماد الصريح (§14)

أي قرار مصادقة/جلسات نهائي يوثق **بالتنسيق مع Phase 08 Security & Governance Architecture ومرحلة IAM** — لا قرارات منفردة هنا (مطابق لـ D-18).

## الاعتماديات

- [django-configuration.md](django-configuration.md) · [logging-standards.md](logging-standards.md).
- [../../repository/security-standards.md](../../repository/security-standards.md) (REP-009).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Security Baseline | المصفوفة الثلاثية عشر بحالتها + قيد الاعتماد |

## المراجع

1. خطة MVB-PH10.5 (§14).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
