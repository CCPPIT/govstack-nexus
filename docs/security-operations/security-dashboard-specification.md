# مواصفة لوحات الأمن — Security Dashboard Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة اللوحات (D-111918 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111918 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

تصميم لوحات متابعة الوضع الأمني — والحرفية الحاكمة — بجرد فعلي.

## النطاق

اللوحات الأربعة · الحرفية · الجسد.

## التفاصيل التقنية

### 1) اللوحات (§20 — الأربعة)

Executive Security Dashboard (Overall Posture · Open Critical Incidents · High-Risk Findings · Security Trend · Affected Services · Incident Recovery Status · Risk Acceptance Overview) · SOC Dashboard (Incoming Events · Active Alerts · Severity Distribution · Incident Queue · Detection Rule Health · False Positive Rate · Investigation Status) · Infrastructure Security Dashboard (Events · Configuration Changes · Vulnerability Trends · Container Findings · IAM Policy Violations · Backup Integrity Alerts) · Government Tenant Security Dashboard (§20.4 — "إذا تم اعتماد Multi-Tenancy، يجب دراسة توفير عرض منفصل لكل جهة حكومية").

### 2) الحرفية الحاكمة والجسد

**"بحيث لا تستطيع جهة الاطلاع على بيانات أو حوادث جهة أخرى"** — متسقة حرفياً مع Tenant Isolation السلفي ("منع الوصول غير المصرح به إلى بيانات المؤسسات الأخرى" — D-111704/111721 — لا flip — والتطابق الموضوعي) — **والجسد الحي**: صفر لوحات منشأة ("إنشاء لوحات مراقبة تشغيلية فعلية" — §30 محظور حرفياً — فحص آلي — صفر Grafana مثبتة) — واللوحات تصور Gate 7 (Operational Readiness) — والMultitenancy غير معتمد سلفاً ("لا يتم اختيار نموذج العزل قبل اعتماد Multi-Tenancy Architecture" — D-111720 — لا flip).

## الاعتماديات

[security-operations-kpi-catalog.md](security-operations-kpi-catalog.md) — D-111919 · [../security/abac-policy-specification.md](../security/abac-policy-specification.md) — فصل المصالح سلفاً · قرار ADR-111917.

## معايير القبول

AC-19 (توثيق Security Dashboards) — الأربعة بالحرفية والجسد الصفري.

## المراجع

- [security-monitoring-specification.md](security-monitoring-specification.md) — D-111902 · [multi-tenant-monitoring-specification.md](multi-tenant-monitoring-specification.md) — D-111921 · قرار ADR-111917.
