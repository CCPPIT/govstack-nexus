# تصميم التحقق من البيئة والتكوين — Environment Validation Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التحقق من البيئة (LDW-004 — الخرج LDW-D04 · §6 و§7) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق سير التحقق من البيئة (§6) والتكوين (§7) — بالنموذج الخماسي الحرفي للنتائج والفصل الرباعي — بجرد فعلي (setup-dev.ps1 يفحص الأدوات فعلاً).

## النطاق

الفئات الأربع عشرة · النموذج الخماسي · متطلبات التكوين السبعة.

## التفاصيل التقنية

### 1) فئات التحقق (§6.1 — الأربع عشرة بالحرفية)

Operating System (Windows Compatibility) · PowerShell (Supported Version) · Git (Installation and Version) · Node.js (Runtime Availability) · Package Manager (pnpm Availability) · Python (Runtime Availability) · Python Environment (Virtual Environment) · PostgreSQL (Connection Availability) · Docker (Runtime Availability **if Required**) · Docker Compose (Compose Availability **if Required**) · Environment Variables (Required Configuration) · Disk Space (Available Capacity) · Ports (Required Port Availability) — والجسد: setup-dev.ps1 يفحص (node · pnpm · python · git) بإصداراتها حرفياً — والفحص الأعمق (PostgreSQL · Docker) تقييم "if Required" بقرار.

### 2) نموذج النتائج (§6.2 — الخماسي الحرفي)

كل فحص ينتج واحدة حصراً: **PASS · WARNING · FAILED · NOT APPLICABLE · NOT CHECKED** — والمثال الحرفي (Git/Node/Python PASS · Docker WARNING · PostgreSQL Connection وEnvironment Variables NOT CHECKED → **Overall Status: NOT READY**) — والحرفية: **"هذا مثال توضيحي وليس تقرير فحص حقيقي"** — والقاعدة الناتجة: فحص FAILED أو متغير إلزامي مفقود = NOT READY — فحص اختياري غائب = WARNING لا فشل.

### 3) متطلبات التحقق من التكوين (§7 — السبعة حرفياً)

وجود نموذج إعدادات `.env.example` عند الحاجة (القائم — 9 مجموعات) · التحقق من المتغيرات الإلزامية ([مطلوب] — production يرفض غيابها فعلاً) · التحقق من صحة عناوين الاتصال · التحقق من توافق الإعدادات مع البيئة (settings ×4) · **منع تشغيل Production Configuration محلياً دون قصد** · **عدم عرض القيم السرية في رسائل الخطأ** · توفير رسائل واضحة للمتغيرات المفقودة.

### 4) الفصل الرباعي (§7 الحرفي)

**Configuration Validation** (فحص قبل التشغيل) · **Configuration Loading** (تحميل عند الإقلاع) · **Secret Retrieval** (جلب الأسرار وقت التشغيل) · **Runtime Configuration** (الاستهلاك الحي) — والجسد يطبقه: القالب الموحد + env_file + production الإلزامي — والفحص الآلي (رابط .env.example) نمط الجدوى.

## الاعتماديات

[powershell-automation-specification.md](powershell-automation-specification.md) — LDW-011 (سكربت الفحص المستقبلي) · [environment-configuration-strategy.md](../containers/environment-configuration-strategy.md) — CON-008 · قرار ADR-11189.

## معايير القبول

AC-04 (تحديد Environment Validation) — الأربع عشرة والخماسي والسبعة والرباعية.

## المراجع

- [../../../../scripts/development/setup-dev.ps1](../../../../scripts/development/setup-dev.ps1) — الجسد · [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009.
