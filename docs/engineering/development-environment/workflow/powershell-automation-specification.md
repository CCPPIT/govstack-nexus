# مواصفة أتمتة PowerShell — PowerShell Automation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الأتمتة (LDW-011 — الخرج LDW-D11 · §15 و§19) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق معمارية سكربتات PowerShell (§15) وأتمتة الإنتاجية (§19) — بالحرفية: **"هذا تصميم مستقبلي، وليس ملفات تم إنشاؤها"** (§15.1) و**"يجب أن تتطلب العمليات Destructive موافقة صريحة وتأكيداً واضحاً"** — بجسد سكربتات قائم ثلاثي.

## النطاق

الهيكل العشري المقترح · الهندسة العشرية · المستويات الأربعة · الأتمتة الثمانية.

## التفاصيل التقنية

### 1) الهيكل المقترح (§15.1 — العشري حرفياً)

scripts/development/: check-environment.ps1 · validate-config.ps1 · start.ps1 · stop.ps1 · restart.ps1 · status.ps1 · logs.ps1 · doctor.ps1 · test.ps1 · clean.ps1 — **"هذا تصميم مستقبلي، وليس ملفات تم إنشاؤها"** — والجسد القائم المجمد: **dev-commands.ps1 · dev-up.ps1 · setup-dev.ps1** (الثلاثة حصراً — فحص آلي بالفاحص — §24: إنشاء PowerShell Scripts فعلية محظور) — والتمديد (العشرة أو dev:* الموحدة) بقرار ADR-11190 معتمد.

### 2) متطلبات هندسة السكربت (§15.2 — العشرية) مقابل الجسد

| # | المتطلب | الجسد القائم |
|---|---|---|
| 1 | PowerShell Error Handling | `$ErrorActionPreference = "Stop"` بالثلاثة |
| 2 | Clear Exit Codes | exit 1 عند فشل الأدوات (setup-dev) |
| 3 | Structured Output | رسائل مرحلية موجهة ([1/3]...) |
| 4 | Safe Defaults | ValidateSet يمنع قيماً خارج القائمة |
| 5 | No Hidden Destructive Actions | clean القائم موثق الحدود حرفياً |
| 6 | Input Validation | [Parameter(Mandatory)] + ValidateSet |
| 7 | Idempotency where applicable | docker compose up -d + فحص .env قبل النسخ |
| 8 | Useful Error Messages | عربية موجهة لكل فشل |
| 9 | No Embedded Secrets | صفر أسرار (فحص آلي) — .env ينسخ من القالب |
| 10 | Logging Without Sensitive Data | رسائل الأدوات والإصدارات حصراً |

### 3) مستويات الأمان (§15.3 — الأربعة الحرفية)

**Read-Only** (فحص وعرض — setup-dev الفحص · doctor المستقبلي) · **Non-Destructive** (تشغيل أو إيقاف — dev-up · docker-down) · **Reversible** (تغييرات قابلة للتراجع) · **Destructive** (حذف بيانات أو موارد) — والحرفية الحاكمة: **"يجب أن تتطلب العمليات Destructive موافقة صريحة وتأكيداً واضحاً"** — متسقة مع مبادئ الاسترداد الستة (LDW-009) وقاعدة Database Data المطلقة (LDW-010).

### 4) أتمتة الإنتاجية (§19 — الثمانية)

Environment Doctor · Unified Start Command · Unified Test Command · Service Status Dashboard · Log Aggregation · Configuration Validation · Dependency Consistency Checks · Workspace Quality Checks — والحرفية الحاكمة: **"يجب ألا تتحول الأتمتة إلى طبقة معقدة تخفي الأخطاء أو تنفذ تغييرات غير متوقعة"** — والقاعدة: أتمتة بسيطة فوق واجهة ROOT-011 (Simple Script Architecture — معالج مخاطر §23 Excessive Automation).

## الاعتماديات

[developer-command-architecture.md](developer-command-architecture.md) — LDW-002 · [../../../../scripts/development/](../../../../scripts/development/) — الجسد الثلاثي · [../workstation/powershell-automation-strategy.md](../workstation/powershell-automation-strategy.md) — WSA-017 · قرار ADR-11190.

## معايير القبول

AC-13 (توثيق PowerShell Script Standards) — العشرية والمستويات والحرفيتان.

## المراجع

- [../../../../scripts/development/dev-commands.ps1](../../../../scripts/development/dev-commands.ps1) — ROOT-011 · [environment-validation-design.md](environment-validation-design.md) — LDW-004.
