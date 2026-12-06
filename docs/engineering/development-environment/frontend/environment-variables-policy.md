# سياسة متغيرات البيئة (Environment Variables Policy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة متغيرات البيئة للواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية متغيرات البيئة (§13): التصنيف الرباعي والقواعد الأمنية السبع — **"مراجعة متغيرات NEXT_PUBLIC_ بعناية"** و**"عدم إرسال Private Variables إلى Browser"** (حرفياً).

## النطاق

التصميم — **بلا تعديل Environment Variables أو ملفاتها** (§24 حرفياً: Modifying Environment Variables · Creating ملفات Configuration محظورة) — والقائم: قاعدة الجذر وقالبها.

## التفاصيل التقنية

### التصنيف الرباعي (§13 حرفياً — بالأدلة)

| الفئة | الأمثلة الحرفية | الدليل الفعلي |
|---|---|---|
| Public Configuration | Public Application URL | **NEXT_PUBLIC_API_BASE_URL قائمة فعلاً** (api-client: process.env["NEXT_PUBLIC_API_BASE_URL"] ?? "/api/v1") + مذكورة بقالب الجذر |
| Private Configuration | Server-Side API URL | قاعدة الجذر (server-side حصراً — لا NEXT_PUBLIC) |
| Development | Local Development Settings | .env المحلي من القالب |
| Testing | Test Environment Settings | settings/testing.py للخلفية — واجهة الاختبار عبر vitest |
| Production | Production Configuration | رفض-الإقلاع الناقص (production.py) + environments/production placeholder |

### القواعد الأمنية السبع (§13 حرفياً — بالتحقق الفعلي)

1. **عدم تخزين Secrets داخل Source Code** — صفر أسرار مدققاً آلياً (فحص السلاسل الممنوعة).
2. **عدم إرسال Private Variables إلى Browser** — NEXT_PUBLIC الوحيدة المزالة-السطر؛ البقية server-side.
3. **مراجعة متغيرات NEXT_PUBLIC_ بعناية** — الوحيدة القائمة API_BASE_URL (عنوان عام لا سر).
4. **التحقق من المتغيرات عند بدء التطبيق** — القاعدة: [مطلوب]/[اختياري] برفض-إقلاع الإنتاج (القالب حرفياً) — تحقق الواجهة الموسع بقرار ADR-1347.
5. **توفير Example Environment File دون بيانات سرية** — .env.example ("لا أسرار حقيقية هنا أبداً" حرفياً).
6. **عدم وضع Credentials حقيقية داخل المستودع** — لا .env فعلي بالمستودع (محقق آلياً).
7. **فصل إعدادات Development عن Production** — ملفات settings منفصلة + environments placeholders.

### ملاحظة التنفيذ الفعلية

الوصول البيئي القائم بنمط **أقواس** (process.env["KEY"]) وفق noPropertyAccessFromIndexSignature (FE-005) — والسياسة الكاملة (ADR-1347) تعتمد لاحقاً دون تغيير الملفات الآن.

## الاعتماديات

[ADR-1347 استراتيجية المتغيرات](../../../decisions/ADR-1347-environment-variables-strategy.md) · [DERS-011 سياسة البيئات](../requirements/ders-development-environment-requirements.md) (DER-014 · No Committed Secrets) · [DEV-DEL-005 تهيئة البيئات](../../devops/environment-configuration.md).

## معايير القبول

- **AC-11**: Environment Variables Policy is Defined — التصنيف والقواعد السبع أعلاه.
- .env.example كما هو — لا .env فعلي — صفر متغير جديد (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-014 الأمن](frontend-security-specification.md) (Secret Exposure).
