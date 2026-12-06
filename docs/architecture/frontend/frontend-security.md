# مواصفة أمان الواجهة الأمامية (Frontend Security Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أمان الواجهة الأمامية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-13 |
| **الخرج المرتبط** | FE-013 — Frontend Security Standards |
| **الإصدار / الحالة** | 1.0 — Proposed (مراجعة منفذة) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

مراجعة أمنية مؤسسة للواجهة: مصفوفة المعايير العشرة بحالتها، الرؤوس المنفذة، وسياسة المصادقة والتخزين المؤجلة بوعي.

## النطاق

- **يشمل:** الرؤوس الأمنية، XSS/CSRF/التوجيه، سياسة NEXT_PUBLIC_، قرار تأجيل نموذج الجلسات.
- **لا يشمل:** نموذج الهوية والجلسات (يتقاطع مع 10.5 Backend Security).

## التفاصيل التقنية

### 1) مصفوفة المعايير العشرة (§16)

| المعيار | الحالة | الدليل/الآلية |
|---|---|---|
| Safe Rendering | ✅ | React escaping افتراضياً — لا dangerouslySetInnerHTML (قاعدة مراجعة) |
| XSS Prevention | ✅ | لا HTML خام + التحقق عند الحدود (FE-005) |
| CSRF Protection | ⏳ | وفق نمط المصادقة عند اعتماده (D-18) |
| Secure Session Handling | ⏳ | مؤجل بوعي — انظر §3 |
| CSP Strategy | ✅ | Report-Only منفذ الآن (§2) — Strict nonce عند النشر |
| No Client-Side Secrets | ✅ | NEXT_PUBLIC_ عامة حصراً؛ فحص أسرار المستودع يغطيه |
| Input Validation | ✅ | FE-012 + تحقق الخادم إلزامي |
| Safe Redirect Handling | ✅ | middleware يحوّل مسارات داخلية حصراً — لا open redirect (لا إعادة توجيه لسلطة خارجية) |
| Dependency Security Scanning | ⏳ | آلي مؤجل D-06 المتبقي؛ مراجعة يدوية موثقة |
| Authorization on Backend | ✅ | قاعدة صريحة: إخفاء الواجهة ليس تفويضاً (FE-003 قاعدة 7) |

### 2) الرؤوس الأمنية المنفذة (next.config headers())

`X-Content-Type-Options: nosniff` · `X-Frame-Options: SAMEORIGIN` · `Referrer-Policy: strict-origin-when-cross-origin` · `Permissions-Policy` محدود (camera=(), microphone=(), geolocation=()) · `Content-Security-Policy-Report-Only` بسياسة أساس (default-src 'self'; script-src 'self' 'unsafe-inline' — Next يحتاج inline للترطيب دون nonce؛ **الهدف**: CSP صارم بـ nonce عند النشر، موثق كخطة).

### 3) قرار تأجيل نموذج الجلسات (D-18)

§16 ينص: لا اختيار لأسلوب تخزين Tokens قبل اعتماد نموذج الهوية والجلسات — **الالتزام الفعلي**: لا تخزين أي Token الآن (لا يوجد مصادقة)، والقرار (httpOnly cookie مقابل Bearer) يوثق في مرحلة المصادقة بالتنسيق مع Backend Security.

## الاعتماديات

- [api-client-architecture.md](api-client-architecture.md) · [../workspace/security-standards.md](../workspace/security-standards.md).
- [../../repository/security-standards.md](../../repository/security-standards.md) (REP-009).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-12 | المصفوفة بحالتها + الرؤوس المنفذة فعلياً + قرار D-18 |

## المراجع

1. خطة MVB-PH10.4 (§16).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
