# سير عمل مطور الـBackend — Backend Developer Workflow

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سير عمل المطور (BE-017 — §19 + §20) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق سير عمل المطور على Windows/PowerShell (§19 + §20) — **"يجب توثيق الأوامر النهائية بعد اعتماد Python Runtime وDependency Manager"** (حرفياً) — فالأوامر أدناه قائمة العمل الحالية، والحسم النهائي بعد القرارين.

## النطاق

تدفق §19 الأربعة عشر + توافق Windows/PowerShell §20 (التسعة) — بجرد فعلي.

## التفاصيل التقنية

### 1) تدفق §19 الأربعة عشر — بالأوامر القائمة

| الخطوة | الأمر الفعلي القائم |
|---|---|
| Open Repository | clone المستودع |
| Select Python Runtime | فحص setup-dev.ps1 (python ضمن الأدوات الإلزامية) |
| Activate Virtual Environment | `python -m venv .venv` ثم `.\.venv\Scripts\Activate.ps1` (setup-dev.ps1 الحرفي) |
| Install Locked Dependencies | `pip install -e ".[dev]"` (Makefile install) |
| Load Backend Configuration | .env من .env.example + DJANGO_SETTINGS_MODULE |
| Run Django Development Server | `python manage.py runserver` (development) + docker-up للخدمات |
| Develop Application Feature | طبقات الوحدة (BE-007/BE-008) |
| Run Unit Tests | `python -m pytest tests/unit -q` (Makefile test) |
| Run Integration Tests | pytest كامل — مع تعميم الطبقات بقرار ADR-1371 |
| Run Lint and Type Checks | `ruff check .` + `ruff format --check .` (النوع معلق بADR-1373) |
| Validate API | `/api/health/` + العقد api-v1.yaml |
| Code Review | PR بCI (lint/format/test) |
| Commit Changes | pre-commit hooks (ruff + عامة) |

### 2) توافق Windows/PowerShell (§20) — التسعة

Python Interpreter Detection (setup-dev) · Virtual Environment Activation (Activate.ps1) · PowerShell Command Compatibility (Makefile help يعرض "الأوامر المتاحة ومكافئات PowerShell" حرفياً) · VS Code Python Interpreter Integration (.venv/Scripts/python.exe — بلا إنشاء .vscode الآن) · Path Handling (مستندات WSA) · File Encoding (UTF-8 للمصادر العربية) · Environment Variable Handling (.env + PowerShell env) · Process Management (dev-commands.ps1) · Local Database Connectivity (docker-up: postgres+redis) — **"يجب أن تكون أوامر الإعداد موثقة ومختبرة في PowerShell، وألا تعتمد على Bash فقط"** (حرفياً — scripts/development الثلاثية .ps1 قائمة).

### 3) الحدود الأمنية

**"أي إعداد أمني أو تغيير في PowerShell يحتاج موافقة منفصلة"** (حرفياً) — قيد مستمر من WSA-017 (Execution Policy) — لا سكربتات جديدة الآن (§25).

## الاعتماديات

[virtual-environment-specification.md](virtual-environment-specification.md) · scripts/development ×3 · Makefile · قراري ADR-1361/1363/1379.

## معايير القبول

AC-18 (توافق Windows وPowerShell عولج) — التسعة بأدلة القائم.

## المراجع

- [../workstation-architecture.md](../workstation-architecture.md) — المحطة (11.1.2) · [../developer-workflow.md](../developer-workflow.md) — سير العمل الأم.
