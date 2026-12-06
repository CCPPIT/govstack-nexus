# Dependency and Supply Chain Audit — تدقيق الاعتماديات وسلسلة التوريد

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تدقيق الاعتماديات (D-112308 — §11) |
| **معرف الوثيقة** | MVB-PH11.1.23-D-112308 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## الغرض

توثيق تدقيق الاعتماديات — بجرد فعلي.

## النطاق

المجالات ×10 · المصفوفة DEP-001..010 · الجسد الحي.

## التفاصيل التقنية

### 1) المصفوفة (§11 — DEP-001..010)

DEP-001 JavaScript Dependency Manifest · DEP-002 Python Dependency Manifest · DEP-003 Lockfile Availability · DEP-004 Version Consistency · DEP-005 Dependency Isolation · DEP-006 Package Registry Strategy · DEP-007 Vulnerability Scanning · DEP-008 License Review · DEP-009 SBOM Strategy · DEP-010 Dependency Update Governance.

### 2) الجرد الحي (أدلة مبدئية آلية)

- **DEP-001 حية فعلاً**: package.json بالجذر وapps (فحص آلي) — **DEP-002 حية فعلاً**: apps/backend/pyproject.toml (فحص آلي) وvenv pinned exact (Django 5.2.20 · DRF 3.16.1 · celery 5.7.0 · psycopg 3.3.9 · pytest 8.4.2 · redis 6.4.0 · ruff 0.17.6).
- **DEP-003 حية فعلاً**: pnpm-lock.yaml 2946 سطراً (فحص آلي — لا flip) — **DEP-005 حية فعلاً**: venv معزول وnode_modules بالworkspace.
- DEP-006/010 حية سلفاً (pnpm workspace governance وdependency-approval-policy — سلاسل 11.1.10 — لا flip) · DEP-007 حية سلفاً (vulnerability-scanning-strategy — سلف — لا flip؛ صفر أدوات فحص مضافة — فحص آلي) · DEP-008/009 حية سلفاً (license-compliance-policy وsbom-standard — ADR-11220/11221 — لا flip) — **والتدقيق الرسمي NOT PERFORMED محفوظ**.

## الاعتماديات

[../engineering/development-environment/](../../docs/engineering/development-environment) — سلاسل الاعتماديات السلفية · [repository-audit-report.md](repository-audit-report.md) — D-112303 · [cicd-readiness-report.md](cicd-readiness-report.md) — D-112312.

## معايير القبول

AC-09 (مراجعة Dependency Management — DEP ×10 والجسد الحي).

## المراجع

- [cicd-readiness-report.md](cicd-readiness-report.md) — D-112312 · [phase-11-validation-strategy.md](phase-11-validation-strategy.md) — D-112301 · قرار ADR-112308.
