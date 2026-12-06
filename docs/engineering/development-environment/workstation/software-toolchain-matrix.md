# مصفوفة عتاد البرمجيات (Software Toolchain Matrix)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة عتاد البرمجيات الأساسي |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية البرمجيات (§6): الأدوات الأساسية الحادي عشر بأولوياتها الحرفية — Required/Conditional — **"لا تعتبر الأدوات معتمدة أو مثبتة فعلياً"** (FINAL GOVERNANCE STATEMENT).

## النطاق

المصفوفة الحادية عشرة بمقابلة الأدلة الفعلية — **بلا تثبيت أي أداة** (§23 حرفياً: Installing VS Code/Extensions/Node/Python/PostgreSQL/Docker Desktop محظورة).

## التفاصيل التقنية

### المصفوفة (§6.1 حرفياً — أحد عشر صفاً)

| الأداة | المسؤولية الحرفية | الأولوية | الدليل الفعلي / الحالة |
|---|---|---|---|
| Windows | نظام التشغيل | **Required** | السياق الحالي — Device Audit معلق |
| VS Code | Code Editor | **Required** | .editorconfig — بلا .vscode (§7.3) |
| PowerShell | Command Automation | **Required** | سكربتات ×3 قائمة |
| Git | Version Control | **Required** | REP-010 |
| Node.js | Frontend Runtime | **Required** | engines ≥20.11 |
| pnpm | JS Package Management | **Required** | 9.15.9 packageManager |
| Python | Backend Runtime | **Required** | ≥3.12 |
| Python Environment Manager | Isolation | **Required** | python -m venv (setup-dev.ps1) — المدير المتقدم قرار معلق (uv/Poetry) |
| PostgreSQL Client | Database Operations | **Required** | مرشح الاختيار — [WSA-010](database-tooling-specification.md) |
| Docker Desktop | Containers | **Conditional** | Should Have — تقييم [WSA-011](container-tooling-assessment.md) |
| Browser | UI & E2E Testing | **Required** | Chromium-based مرشح — [WSA-012](browser-api-tooling-specification.md) |

### الأدوات المفصلة بمساراتها

Frontend: [WSA-008](frontend-toolchain-specification.md) · Backend: [WSA-009](backend-toolchain-specification.md) · VS Code: [WSA-005](vscode-configuration-strategy.md) · PowerShell: [WSA-006](powershell-automation-strategy.md) · Git: [WSA-007](git-workstation-strategy.md).

### قاعدة الاعتماد

الأداة Required تصف حالة التصميم لا التثبيت — والاعتماد الفعلي يجري بعد Device Audit وCompatibility Review والموافقة المستقلة (§23/FINAL GOVERNANCE STATEMENT حرفياً) — عبر بوابات القرار (ADR-11121..11136).

## الاعتماديات

[مواصفة المحطة WSA-001](workstation-architecture-specification.md) (خط الأساس §19) · [DERS-014 CI والتحكم](../requirements/ci-requirements.md) · [مصفوفة التوافق DEV-003](../../devops/toolchain-compatibility-matrix.md).

## معايير القبول

- **AC-04**: توثيق Software Toolchain — المصفوفة الحادية عشرة بالأولويات الحرفية.
- صفر تثبيت — كل الأدوات بحالة تصميم موثقة (§23 حرفياً).

## المراجع

1. [سجل القرارات WSA-017](adr-register.md).
2. [مصفوفة التوافق DEV-003](../../devops/toolchain-compatibility-matrix.md).
