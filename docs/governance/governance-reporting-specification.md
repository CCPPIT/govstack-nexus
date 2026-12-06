# Governance Reporting Specification — مواصفة تقارير الحوكمة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقارير الحوكمة (D-112218 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112218 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق لوحات تقارير الحوكمة الثلاث — بجرد فعلي.

## النطاق

اللوحات الثلاث ومؤشراتها · الجسد.

## التفاصيل التقنية

### 1) لوحة Executive Governance (§19 — السبعة)

Overall Governance Status · Critical Policy Violations · Infrastructure Compliance · Open Exceptions · Unapproved Changes · Critical Drift · Security Control Coverage.

### 2) لوحة Engineering (§19 — الستة)

IaC Policy Results · Failed Policy Evaluations · Drift Detection Results · Configuration Changes · Infrastructure Validation · Remediation Status.

### 3) لوحة Compliance (§19 — الستة)

Control Compliance Rate · Evidence Coverage · Overdue Exceptions · Audit Findings · Control Ownership · Remediation Progress.

### 4) الجسد الفعلي

**صفر لوحات فعلية** (لا Dashboards ولا بيانات حوكمة — فحص آلي — §29 يحظر) — والتصميم جاهز عند Gate 1 وGate 9 — والمؤشرات التفصيلية بـ[governance-kpi-catalog.md](governance-kpi-catalog.md) (D-112219).

## الاعتماديات

[governance-kpi-catalog.md](governance-kpi-catalog.md) — D-112219 · [compliance-evidence-specification.md](compliance-evidence-specification.md) — D-112217 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201.

## معايير القبول

AC-20 (تصميم Governance Reporting — اللوحات الثلاث بمؤشراتها التسعة عشرية).

## المراجع

- [governance-validation-report.md](governance-validation-report.md) — D-112225 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · قرار ADR-112218.
