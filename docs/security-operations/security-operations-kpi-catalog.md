# كتالوج مؤشرات عمليات الأمن — Security Operations KPI Catalog

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كتالوج KPIs (D-111919 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111919 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق مؤشرات قياس عمليات الأمن — والحرفية الحاكمة: **"يجب تحديد Baseline قبل وضع أهداف رقمية نهائية"** — بجرد فعلي.

## النطاق

المؤشرات الاثنا عشرية · الحرفية · الجسد.

## التفاصيل التقنية

### 1) المؤشرات (§21 — الاثنا عشرية)

MTTD (Mean Time to Detect) · MTTA (Mean Time to Acknowledge) · MTTR (Mean Time to Respond/Recover، **"مع تحديد المقصود بدقة"**) · Incident Volume · Critical Incident Count · Alert Accuracy · False Positive Rate · Detection Coverage · Incident Recurrence · Runbook Coverage · Log Source Coverage · Recovery Success Rate.

### 2) الحرفية والجسد

**"يجب تحديد Baseline قبل وضع أهداف رقمية نهائية"** — متسقة حرفياً مع حرفيات السلف ("لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي" — §29 — D-111824 و"لا تُحدد مستويات توثيق عالية من غير وجود محتوى فعلي قابل للتوثيق" — D-111213 — لا flip — التطابق الموضوعي) — **والجسد الحي**: صفر قياسات تشغيلية (لا SIEM ولا Alerts فعلية — فحص آلي) — والKPIs إطار Gate 8 (Final Governance Approval) — والتقاطع السلفي (False Positive Rate بمقاييس 11.1.18 — D-111824 — وتقارير 11.1.18 الأمنية لا تتضمن KPIs تشغيلية — لا flip).

## الاعتماديات

[security-alert-management.md](security-alert-management.md) — جودة التنبيهات · [security-dashboard-specification.md](security-dashboard-specification.md) — D-111918 · قرار ADR-111918.

## معايير القبول

AC-20 (تحديد Security Operations KPIs) — الاثنا عشرية بالحرفية والجسد الصفري.

## المراجع

- [../security-testing/security-validation-metrics.md](../security-testing/security-validation-metrics.md) — المقاييس السلفية · [security-operations-validation-report-template.md](security-operations-validation-report-template.md) — D-111925 · قرار ADR-111918.
