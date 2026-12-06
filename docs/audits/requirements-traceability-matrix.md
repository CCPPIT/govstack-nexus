# Requirements Traceability Matrix (RTM) — مصفوفة تتبع المتطلبات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة التتبع (D-112320 — §23) |
| **معرف الوثيقة** | MVB-PH11.1.23-D-112320 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## الغرض

توثيق ربط المتطلبات بالتصميم والتحقق والدليل — بجرد فعلي — **"يجب استخدام المعرفات الحقيقية للمتطلبات عند توفرها، وعدم اختراع حالة تنفيذ لها"** (§23 حرفياً).

## النطاق

القالب ×5 · القالب السداسي · القاعدة الحرفية.

## التفاصيل التقنية

### 1) قالب الصف (§23 — الخماسي)

| Requirement ID | Design Reference | Verification | Evidence | Status |
|---|---|---|---|---|
| REQ-001 | Architecture Document | Design Review | Review Record | Pending |
| REQ-002 | Security Specification | Security Review | Security Report | Pending |
| REQ-003 | Database Specification | Configuration Review | Audit Evidence | Pending |
| REQ-004 | Backup Specification | Recovery Review | Recovery Test | Pending |
| REQ-005 | CI/CD Specification | Pipeline Validation | CI Report | Pending |
| REQ-006 | Governance Specification | Policy Review | Policy Evidence | Pending |

### 2) القاعدة الحرفية والربط الحي

**"عدم اختراع حالة تنفيذ لها"** حرفياً — والحالات **Pending حصراً** (لا تنفيذ مصطنع) — والمعرفات الحقيقية عند توفرها: AC السلفية (11.1.13..11.1.22 — LIT والخريطات) وADR السلفية — والأدلة الفعلية الحالية: فاحص المراحل (LIVE ×3 لكل مرحلة — ruff وpytest وcompose) وBattery 51 — والربط الرسمي يكتمل عند التدقيق المعتمد (Gate) — **والتدقيق الرسمي NOT PERFORMED محفوظ**.

## الاعتماديات

[cross-phase-consistency-matrix.md](cross-phase-consistency-matrix.md) — D-112319 · [readiness-scoring-report.md](readiness-scoring-report.md) — D-112323 · [../validation/phase-11.1.22-validation-report.md](../validation/phase-11.1.22-validation-report.md) — نمط VR السلفي.

## معايير القبول

AC-21 (إعداد Requirements Traceability Matrix — السداسي بالقاعدة الحرفية).

## المراجع

- [audit-findings-register.md](audit-findings-register.md) — D-112321 · [phase-11-validation-strategy.md](phase-11-validation-strategy.md) — D-112301 · قرار ADR-112320.
