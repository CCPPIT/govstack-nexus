# سجل قرارات محطة العمل (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات معمارية محطة العمل |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

خريطة قرارات المرحلة الستة عشر (§20) — **"كل قرار مقترح حتى اعتماده"** — بالبنية الحرفية الموحدة (السياق · بيان المشكلة · محددات القرار · البدائل · القرار المقترح · العواقب · المخاطر + الآثار الثلاثة · حالة الاعتماد).

## النطاق

سجل ADR-11121..11136 بمستنداته التفصيلية — وفق عرف المستودع السجلين المتكاملين.

## التفاصيل التقنية

### جدول السجل (§20 حرفياً)

| القرار | العنوان | الوثيقة التفصيلية | الحالة |
|---|---|---|---|
| ADR-11121 | Workstation Operating System | [WSA-002](operating-system-architecture.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11122 | Windows Development Strategy | [WSA-002](operating-system-architecture.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11123 | WSL2 Adoption | [WSA-002](operating-system-architecture.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11124 | Hardware Baseline | [WSA-003](hardware-requirements-matrix.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11125 | VS Code as Primary Editor | [WSA-005](vscode-configuration-strategy.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11126 | VS Code Extension Governance | [WSA-005](vscode-configuration-strategy.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11127 | PowerShell Automation Strategy | [WSA-006](powershell-automation-strategy.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11128 | Git Workstation Strategy | [WSA-007](git-workstation-strategy.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11129 | Frontend Toolchain | [WSA-008](frontend-toolchain-specification.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11130 | Backend Toolchain | [WSA-009](backend-toolchain-specification.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11131 | PostgreSQL Client Selection | [WSA-010](database-tooling-specification.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11132 | Docker Desktop Adoption | [WSA-011](container-tooling-assessment.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11133 | Browser & API Tooling | [WSA-012](browser-api-tooling-specification.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11134 | Workstation Security Baseline | [WSA-013](workstation-security-baseline.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11135 | Project Storage Location | [WSA-014](filesystem-storage-strategy.md) | Proposed — Pending Approval (بوابة §24) |
| ADR-11136 | Workstation Backup Strategy | [WSA-016](backup-recovery-strategy.md) | Proposed — Pending Approval (بوابة §24) |

### الملفات الفعلية (docs/decisions/)

ADR-11121-workstation-operating-system · ADR-11122-windows-development-strategy · ADR-11123-wsl2-adoption · ADR-11124-hardware-baseline · ADR-11125-vscode-primary-editor · ADR-11126-vscode-extension-governance · ADR-11127-powershell-automation-strategy · ADR-11128-git-workstation-strategy · ADR-11129-frontend-toolchain · ADR-11130-backend-toolchain · ADR-11131-postgresql-client-selection · ADR-11132-docker-desktop-adoption · ADR-11133-browser-api-tooling · ADR-11134-workstation-security-baseline · ADR-11135-project-storage-location · ADR-11136-workstation-backup-strategy.

### التسجيل المركزي

قرار المرحلة **C-33** (معمارية المحطة الموحدة — Device Audit معلق) والمؤجل **D-46** (لا تعديل جهاز قبل فحص وموافقة — §23 حرفياً) مسجلان بالـ[السجل المركزي](../../../architecture/repository/repository-decisions.md) بعد C-32/D-45.

## الاعتماديات

كل وثائق WSA-001..016 · سلسلة ADR-11101..11115 (المرحلة 11.1) · السجل المركزي.

## معايير القبول

- **AC-18**: توثيق جميع ADRs — الجدول الست عشري أعلاه بملفاته الفعلية.
- كل قرار Proposed — لا انتقال حالة بلا بوابة معتمدة.

## المراجع

1. [فهرس قرارات البنية](../../../decisions/README.md) — السجلان المتكاملان.
2. سجل المرحلة 11.1 (ADR-11101..11115).
