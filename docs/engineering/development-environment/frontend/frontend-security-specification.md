# مواصفة أمن الواجهة الأمامية (Frontend Security Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة متطلبات أمن الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الأمن (§17): المتطلبات الأساسية الأحد عشر والمبدأ الحاكم — **"Frontend Access Control لا يحل محل Backend Authorization. يجب على Backend التحقق من صلاحيات المستخدم في كل عملية حساسة"** (حرفياً).

## النطاق

التصميم — **بلا تنفيذ Authentication أو تعديل الرؤوس** (§24 حرفياً: Implementing Authentication محظور) — والقائم: رؤوس أمنية قائمة فعلاً.

## التفاصيل التقنية

### المتطلبات الأساسية الأحد عشر (§17 حرفياً — بالأدلة/الحالة)

| المتطلب | الحالة الفعلية |
|---|---|
| Dependency Security | **فجوة CI مسجلة** — الأداة بقرار معتمد |
| XSS Prevention | ✓ أساس: reactStrictMode + CSP Report-Only (default-src 'self') + التحقق المخطط |
| Secure Authentication Flow | مرشح — رهنا IAM (عرف D-42) — بلا تنفيذ (§24) |
| Secure Cookie Strategy | **بقرار معتمد** — بلا كوكي مصادقة قائم (middleware يقرأ كوكي لغة فقط) |
| CSRF Assessment | مرشح — رهن نمط المصادقة المعلق |
| Content Security Policy Assessment | ✓ **قائم فعلاً**: CSP Report-Only ("الهدف Strict بـnonce عند النشر" — next.config.mjs حرفياً) |
| Safe File Upload Handling | مرشح — رهن أول upload فعلية |
| Avoid Secret Exposure | ✓ صفر أسرار + NEXT_PUBLIC الوحيدة عنوان عام (FE-011) |
| Secure Error Handling | ✓ error.tsx/not-found.tsx قائمتان + بنية أخطاء مشتركة |
| Avoid Sensitive Data in Browser Storage | المبدأ الحاكم — لا تخزين حساس قائم |
| Route and Action Authorization | حزم البوابات تعزل المسارات — **والتحقق الخلفي بالمبدأ أدناه** |

### المبدأ الحاكم (§17 حرفياً)

**"Frontend Access Control لا يحل محل Backend Authorization. يجب على Backend التحقق من صلاحيات المستخدم في كل عملية حساسة."** — والمطابقة البنيوية: حزم البوابات السبع (public/government/provider/architect/admin/governance) تنظيم عرضي — والتحقق الفعلي بالخلفية (DRF permissions — DERS-005) — وحرفياً DEA-012: "عدم الاعتماد على إخفاء عناصر الواجهة فقط".

### الرؤوس القائمة الفعلية (next.config.mjs — كما هي بلا تعديل)

X-Content-Type-Options: nosniff · X-Frame-Options: SAMEORIGIN · Referrer-Policy: strict-origin-when-cross-origin · Permissions-Policy (camera/microphone/geolocation مغلقة) · **Content-Security-Policy-Report-Only** — والتشديد إلى Strict-مفعلة بقرار أمني مستقبلي (ADR-1348) بعد قياس الانتهاكات.

## الاعتماديات

[ADR-1348 استراتيجية أمن الواجهة](../../../decisions/ADR-1348-frontend-security-strategy.md) · [سجل frontend-security القديم](../../../architecture/frontend/frontend-security.md) · [DERS-013 الأمن](../requirements/security-requirements.md) · [FE-011 المتغيرات](environment-variables-policy.md).

## معايير القبول

- **AC-14**: Frontend Security Requirements are Documented — الأحد عشر والمبدأ الحاكم والرؤوس القائمة أعلاه.
- next.config.mjs كما هو — صفر Authentication منفذ (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. سجلات ISA ×25 — الحدود المعمارية (DEA-012).
