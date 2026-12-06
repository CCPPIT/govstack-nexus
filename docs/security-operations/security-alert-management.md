# مواصفة إدارة التنبيهات — Security Alert Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة التنبيهات (D-111910 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111910 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق إدارة التنبيهات الأمنية من الإنشاء إلى التحديد — بجرد فعلي.

## النطاق

الدورة · الشدة الخماسية · السجل الاثنا عشرية · الجودة الستة.

## التفاصيل التقنية

### 1) الدورة (§12.1) والشدة (§12.2 — الخماسية)

Alert Generated → Alert Enrichment → Triage → Classification → (Confirmed Incident? — YES: Incident Creation / NO: Close or Tune Rule) — والشدة الخماسية (Critical تهديد مؤكد أو محتمل ذو أثر بالغ · High · Medium · Low · Informational) — **والجسد الحي**: صفر تنبيهات فعلية (لا SIEM — فحص آلي) — والشدة الخماسية متسقة حرفياً مع مصفوفة المخاطر السلفية 5×4 (D-111807 — لا flip).

### 2) سجل التنبيه (§12.3 — الاثنا عشرية) والجودة (§12.4 — الستة) والحرفية

Alert ID · Detection Rule · Timestamp · Source · Affected Asset · Related Identity · Severity · Confidence · Evidence · Status · Assigned Analyst · Investigation Reference — والجودة: False Positive Rate · Alert Volume · Duplicate Alerts · Detection Coverage · Alert Aging · Triage Time — **"الهدف هو تقليل الضوضاء وتحسين جودة التنبيهات، وليس زيادة عددها"** — متسقة حرفياً مع "لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي" (§21 — D-111919 — لا flip) — والتقاطع السلفي (False Positive Rate بمقاييس 11.1.18 — D-111824 — لا flip).

## الاعتماديات

[detection-rules-catalog.md](detection-rules-catalog.md) — D-111908 · [incident-management-specification.md](incident-management-specification.md) — D-111911 · قرار ADR-111911.

## معايير القبول

AC-11 (إعداد Alert Management Lifecycle) — الدورة والشدة والسجل والجودة بالحرفية.

## المراجع

- [event-normalization-specification.md](event-normalization-specification.md) — D-111905 · [security-operations-kpi-catalog.md](security-operations-kpi-catalog.md) — D-111919 · قرار ADR-111911.
