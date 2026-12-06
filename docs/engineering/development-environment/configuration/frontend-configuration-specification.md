# مواصفة تكوين الواجهة — Frontend Configuration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تكوين الواجهة (CFG-003 — الخرج CFG-D03 · §6) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معمارية تكوين Next.js (§6) — بالتمييز الحرفي بين **Public Variables** (بادئة `NEXT_PUBLIC_`) و**Server-Only Variables** — ومتطلبات الأمن الستة — بجرد فعلي للمتغير العام القائم.

## النطاق

الفئات الست · الحدود العامة · الأمن الستة · الجسد.

## التفاصيل التقنية

### 1) فئات تكوين الواجهة (§6.1 — الستة)

Application Identity (Application Name) · Environment (Development / Production) · Public API Endpoint (API Base URL) · Localization (Default Locale — i18n القائمة) · Feature Flags (Feature Availability — تقييم CFG-010) · Analytics وError Reporting (Monitoring Configuration — مؤجلة بقراراتها).

### 2) الحدود العامة (§6.2 — النوعان الحرفيان)

**Public Variables**: "قيم مسموح بإتاحتها للمتصفح، وفق آلية Next.js المعتمدة، مثل المتغيرات ذات البادئة `NEXT_PUBLIC_`" — **Server-Only Variables**: "قيم لا يجوز كشفها للمتصفح" (Database Credentials · Private API Keys · Secret Tokens · Internal Service Credentials) — والجسد القائم المنفذ: **NEXT_PUBLIC_API_BASE_URL** متغيراً عاماً وحيداً بالقالب، يستهلكه api-client.ts بأقواس (وصول مقيّد وفق noPropertyAccessFromIndexSignature) مع افتراضي آمن — وصفر أسرار واجهة.

### 3) متطلبات أمن الواجهة (§6.3 — الستة حرفياً) مقابل الجسد

| المتطلب | الحالة |
|---|---|
| عدم تضمين Private Secrets في Client Bundle | منفذ — صفر أسرار + .dockerignore (**/.env) |
| مراجعة جميع المتغيرات التي تصل إلى المتصفح | منفذ للمتغير الوحيد (NEXT_PUBLIC_ الوحيد موثق) |
| عدم اعتبار المتغير العام وسيلة لحماية البيانات | الحرفية قيد دائم — Public لا يعني آمن |
| التحقق من API Endpoint | api-client: قيمة env أو الافتراضي داخل نفس الأصل |
| الفصل بين إعدادات Server وClient Components | بنية FSD القائمة (shared/api — server-safe) |
| عدم وضع أسرار بمصادر العميل | فحص آلي مستمر (صفر أسرار) |

### 4) الاستراتيجية المستهدفة

كل متغير عام جديد (i18n · Analytics) يمر بالمراجعة (AC-11 — الفصل Public/Private) — والامتداد بقرار ADR-11201 — بلا تعديل Next.js Configuration (§24) — وسلف FE-011 (متغيرات البيئة) مرجع البنية.

## الاعتماديات

[../frontend/environment-variables-policy.md](../frontend/environment-variables-policy.md) — FE-011 · [../frontend/api-client-specification.md](../frontend/api-client-specification.md) — FE-009 · قرار ADR-11201.

## معايير القبول

AC-03 (توثيق Frontend Configuration) — الستة والنوعان والأمن الستة · AC-11 (الفصل بين Public وPrivate) — الحدود الحرفية.

## المراجع

- [../../../.env.example](../../../../.env.example) — NEXT_PUBLIC_API_BASE_URL · [configuration-security-checklist.md](configuration-security-checklist.md) — Public Secret Exposure (Critical).
