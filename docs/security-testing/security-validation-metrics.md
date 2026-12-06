# مقاييس التحقق الأمني — Security Validation Metrics

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | المقاييس (D-111824 — §29) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111824 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق قياس تغطية وفاعلية الأنشطة الأمنية "بمقاييس واضحة وقابلة للقياس" (§29) — والحرفية الحاكمة: **"لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي"** — بجرد فعلي.

## النطاق

المقاييس العشرية · الحرفية · الجسد.

## التفاصيل التقنية

### 1) المقاييس (§29 — العشرية)

| Metric | Purpose |
|---|---|
| Threat Coverage | Percentage of identified threats with documented mitigations |
| Attack Surface Coverage | Percentage of entry points with security tests |
| Vulnerability Detection Rate | Findings by severity |
| False Positive Rate | Ratio of invalid findings |
| Mean Time to Remediate | Time from detection to closure |
| Regression Detection Rate | Previously fixed issues resurfacing |
| Test Execution Coverage | Planned versus executed |
| Finding Aging | Age of unresolved findings |
| Compliance Control Coverage | Mapped controls with test evidence |
| Audit Evidence Readiness | Availability of required evidence |

### 2) الحرفية الحاكمة والجسد

**"لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي"** — متسقة حرفياً مع حرفية حية سلفية مطابقة ("لا تُحدد مستويات توثيق عالية من غير وجود محتوى فعلي قابل للتوثيق" — D-111213 — لا flip — التطابق الموضوعي) — **والجسد الحي**: صفر قياسات أمنية منفذة (صفر أدوات — §36 — "ليست نتائج فعلية") — والمقاييس تعرّف بوابة التحقق النهائية (Gate 8 — §37) وEvidence Readiness (Compliance Evidence — AST-005 — D-111802) — والبطارية الحية نمطاً (46 فاحصاً — القياس الآلي القائم — نمطاً).

## الاعتماديات

[vulnerability-findings-register.md](vulnerability-findings-register.md) — D-111823 · [security-testing-strategy.md](security-testing-strategy.md) — D-111801 · قرار ADR-111824.

## معايير القبول

AC-24 (توثيق Metrics) — العشرية بالحرفية والجسد الفارغ.

## المراجع

- [../security/government-security-governance.md](../security/government-security-governance.md) — D-111723 · [security-validation-report-template.md](security-validation-report-template.md) — D-111825 · قرار ADR-111824.
