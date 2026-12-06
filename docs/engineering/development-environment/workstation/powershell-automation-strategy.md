# استراتيجية أتمتة PowerShell (PowerShell Automation Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية أتمتة PowerShell للسكربتات |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية PowerShell (§8): **"PowerShell سيكون واجهة تنفيذ الأوامر الأساسية على Windows"** — المسؤوليات التسعة ومعايير الهندسة التسعة — **"هذا هيكل مقترح فقط، ولا يعني إنشاء الملفات"** (§8.2 حرفياً).

## النطاق

التصميم الكامل للسكربتات — **بلا سكربت جديد ولا تشغيل Setup Scripts** (§23 حرفياً) — والقائم: سكربتات ×3 بأسمائها الفعلية.

## التفاصيل التقنية

### مسؤوليات PowerShell (§8.1 حرفياً — تسع)

Repository Navigation · Dependency Installation · Development Server Execution · Test Execution · Build Commands · Git Operations · Environment Validation · Local Service Management · Development Automation.

### الهيكل المقترح مقابل القائم الفعلي (§8.2)

| الهيكل المقترح (§8.2 — 9 ملفات) | القائم الفعلي (أدلة حية) | الحكم |
|---|---|---|
| development/setup.ps1 | **setup-dev.ps1** (يفحص node/pnpm/python/git · يخيل .env · pnpm install · python -m venv .venv) | مكافئ قائم باسم فعلي مختلف |
| development/start.ps1 | **dev-up.ps1** | مكافئ قائم |
| development/stop.ps1 | — (docker:down / dev-commands) | مقترح غير منشأ |
| development/status.ps1 | — | مقترح غير منشأ |
| validation/environment-check.ps1 | setup-dev.ps1 (فحص الأدوات) يغطي جزئياً | مقترح غير منشأ |
| validation/dependencies-check.ps1 | — | مقترح غير منشأ |
| validation/repository-check.ps1 | validate:structure + 29 مدقق | تغطية قائمة بأسماء مختلفة |
| maintenance/clean.ps1 | Makefile clean | مكافئ قائم |
| maintenance/diagnostics.ps1 | — | مقترح غير منشأ |

**"هذا هيكل مقترح فقط، ولا يعني إنشاء الملفات"** — الأسماء الفعلية الثلاثة (setup-dev · dev-up · dev-commands) هي المصادر الحية — وأي سكربت جديد (stop · status · checks · diagnostics) بقرار معتمد وموافقة مستقلة (§23).

### معايير هندسة السكربتات (§8.3 حرفياً — تسع)

Error Handling · Exit Codes · Parameter Validation · Safe Execution · Logging · Idempotency where appropriate · Clear User Feedback · **No Hardcoded Secrets** · **No Destructive Default Actions** — **"يجب أن يكون لكل Script وصف واضح ومدخلات ومخرجات وسلوك فشل محدد"** — والقائم يستوفي النمط: $ErrorActionPreference="Stop" + معاملات Mandatory + تعليقات سطر-بعلى-سطر عربية + رسائل "التالي:".

### واجهة الأوامر الموحدة

dev-commands.ps1 ببارامتر -Command يوازن Makefile (ROOT-011) — التكافؤ مراجَع (عرف DEA-010/ADR-11114) — Scripts Controlled Execution (ExecutionPolicy) ضمن [خط الأساس الأمني WSA-013](workstation-security-baseline.md).

## الاعتماديات

[ADR-11127 استراتيجية الأتمتة](../../../decisions/ADR-11127-powershell-automation-strategy.md) · [DERS-020 الإنتاجية](../requirements/ders-development-environment-requirements.md) (Consistent Commands · Automated Validation) · [سير العمل DEA-010](../developer-workflow.md).

## معايير القبول

- **AC-07**: توثيق PowerShell Architecture — المسؤوليات والهيكل المقترح والمعايير التسع أعلاه.
- صفر سكربت جديد — scripts/development بالثلاثة كما هي (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [خط الأساس الأمني WSA-013](workstation-security-baseline.md) (Scripts Controlled Execution).
