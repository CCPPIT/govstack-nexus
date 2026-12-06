# Workstation Readiness Report — تقرير جاهزية بيئة التطوير

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | جاهزية Workstation (D-112304 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.23-D-112304 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## الغرض

توثيق مصفوفة التحقق الاثني عشرية — بجرد فعلي — **"لا يتم الادعاء بأن جهاز المطور يحقق هذه المتطلبات قبل فحصه فعلياً"** (§7 حرفياً).

## النطاق

المصفوفة WSA-001..012 · الجرد الحي.

## التفاصيل التقنية

### 1) المصفوفة (§7 — WSA-001..012)

| ID | Item | Expected Evidence |
|---|---|---|
| WSA-001 | Operating System | System Information |
| WSA-002 | Git | Version and Repository Access |
| WSA-003 | Node.js | Runtime Version |
| WSA-004 | pnpm | Package Manager Availability |
| WSA-005 | Python | Runtime Version |
| WSA-006 | Python Environment | Isolated Environment |
| WSA-007 | VS Code | Workspace Readiness |
| WSA-008 | PostgreSQL Client | Connection Capability |
| WSA-009 | Docker | Runtime Availability if Approved |
| WSA-010 | PowerShell | Command Execution |
| WSA-011 | Disk Capacity | Available Storage |
| WSA-012 | Development Documentation | Setup Instructions |

### 2) الجرد الحي (أدلة مبدئية آلية — بيئة الفحص الحالية)

- WSA-005/006 **حية فعلاً**: Python 3.13.18 بvenv معزول (/tmp/nexus-venv — Django 5.2.20 · DRF 3.16.1 · celery 5.7.0 · psycopg 3.3.9 · pytest 8.4.2 · pytest-django · redis 6.4.0 · ruff 0.17.6) — العزل تحقق فعلياً.
- WSA-003/004: node/pnpm بصلاحيات البيئة الحالية — النسخ موثقة بسلاسل السلف (لا flip) وتفحص رسمياً لاحقاً.
- WSA-009: **Docker غير متاح محلياً** (بلا daemon — فحص آلي) — "Runtime Availability if Approved" — والبنية الحية بالcompose بلا daemon محلي (Finding F-002 موثق).
- WSA-012: Development Documentation حية (Makefile help وREADME و[../engineering/development-environment/development-environment-architecture.md](../engineering/development-environment/development-environment-architecture.md) سلفاً).
- WSA-001/002/007/008/010/011 تصورية لجهاز المطور الرسمي — **"لا يتم الادعاء"** حرفياً — والتدقيق الرسمي NOT PERFORMED محفوظ.

## الاعتماديات

[phase-11-validation-strategy.md](phase-11-validation-strategy.md) — D-112301 · [../engineering/development-environment/development-environment-architecture.md](../engineering/development-environment/development-environment-architecture.md) — سلف البيئة · [audit-findings-register.md](audit-findings-register.md) — D-112321.

## معايير القبول

AC-05 (مراجعة جاهزية Workstation — WSA ×12 بلا ادعاء قبل الفحص حرفياً).

## المراجع

- [frontend-readiness-report.md](frontend-readiness-report.md) — D-112305 · [audit-findings-register.md](audit-findings-register.md) — D-112321 · قرار ADR-112304.
