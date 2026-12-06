# مواصفة اختبار البريد المحلي — Email Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة اختبار البريد (LS-006 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق خدمة اختبار البريد المحلي (§8) — **Decision: SHOULD — PENDING APPROVAL** (§8 حرفياً) — دون تثبيت Mailpit أو MailHog (§24 حصراً).

## النطاق

الأمثلة الخمسة §8.1 + الأدوات الثلاث §8.2 + المعمارية §8.3 + المتطلبات الستة §8.4 — بجرد فعلي.

## التفاصيل التقنية

### 1) أمثلة الحاجة المحتملة (§8.1)

Account Verification · Password Reset · Organization Invitations · Provider Notifications · Review Status Notifications — **لا واحدة منفذة** — المصادقة كلها رهان IAM — و**لا تكوين بريد بالإعدادات** (فحص آلي: صفر EMAIL_ بconfig/settings — Django الافتراضي غير ملموس).

### 2) الأدوات المرشحة الثلاث (§8.2)

| Tool | Purpose | الوضع |
|---|---|---|
| Mailpit | Local Email Capture | **المرشح الأول للتقييم** (حرفياً — "وليس أداة معتمدة نهائياً") — غائب عن compose (فحص آلي = 0) |
| MailHog | Email Testing | مرشح ثانٍ — غائب |
| Console Email Backend | Development Output | بديل صفر-تكلفة (Django console) — بلا تكوين قائم — المرشح الأرجح لProfile A |

**Mailpit هو المرشح الأول للتقييم، وليس أداة معتمدة نهائياً** (§8.2 حرفياً) — القرار: ADR-1422 (Pending) بمعايير §4.2.

### 3) المعمارية (§8.3) — مقترحة بلا تنفيذ

Django Application → Email Backend → Local SMTP Service → Email Capture → Developer Inspection — والفعلي: لا SMTP محلي ولا Capture (غياب كامل موثق).

### 4) المتطلبات الستة (§8.4) — معلقة بقرار ADR-1422

Capture Outgoing Emails · Inspect Email Content · Inspect HTML and Text · Verify Subject and Recipients · **Prevent Accidental External Delivery** · Support Email Template Testing — والحرفية الحاكمة: **"يجب ضمان عدم إرسال رسائل التطوير إلى عناوين حقيقية بالخطأ"** — قيد مستمر (تخفيف Email Sent Externally — High) — وConsole Backend القياسي هو الضمان البنيوي الأقوى حتى القرار.

### 5) الحدود

لا تثبيت Mailpit/MailHog (§24 حصراً) · لا تكوين بريد جديد بالإعدادات (§24: تعديل Windows إعدادات — وعرف §24 التكوين) — التصميم جاهز بقرار.

## الاعتماديات

[service-inventory.md](service-inventory.md) · [development-profiles.md](development-profiles.md) — LS-016 (المواقع بالملامح) · قرار ADR-1422.

## معايير القبول

AC-06 (استراتيجية اختبار البريد معرفة) — الثلاثة والستة بالحرفية.

## المراجع

- [../backend/backend-readiness-report.md](../backend/backend-readiness-report.md) · [local-services-readiness-report.md](local-services-readiness-report.md) — DBE-020.
