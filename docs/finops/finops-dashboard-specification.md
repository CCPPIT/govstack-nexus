# FinOps Dashboard Specification — مواصفة لوحات FinOps

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة اللوحات (D-112121 — §23) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112121 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق تصميم لوحات FinOps الأربع — بجرد فعلي.

## النطاق

اللوحات الأربع ومؤشراتها · الجسد.

## التفاصيل التقنية

### 1) لوحة Executive (§23 — الستة)

Total Monthly Cost · Budget vs Actual · Forecast vs Actual · Cost Growth · Cost per Tenant · Cost Optimization Savings.

### 2) لوحة Engineering (§23 — الستة)

CPU and Memory Cost · Database Cost · Storage Cost · Network Cost · Service Cost · Resource Utilization.

### 3) لوحة AI Cost (§23 — الخمسة)

Cost per Model · Tokens Consumed · Cost per Task · Cost per Tenant · Provider Spending.

### 4) لوحة Governance (§23 — الخمسة)

Budget Approval Status · Unallocated Cost · Cost Anomalies · Unapproved Resources · Cost Policy Violations.

### 5) الجسد الفعلي

**صفر لوحات فعلية** (لا Dashboards ولا بيانات تكلفة — فحص آلي — Grafana مرشح لا معتمد — ADR-112122 — و"تثبيت FinOps Tools" خارج النطاق §32) — والتصميم جاهز عند Gate 1 Cost Visibility وGate 4.

## الاعتماديات

[finops-kpi-catalog.md](finops-kpi-catalog.md) — D-112122 · [cloud-cost-model.md](cloud-cost-model.md) — D-112103 (Pipeline) · [finops-architecture.md](finops-architecture.md) — D-112101.

## معايير القبول

AC-21 (تصميم FinOps Dashboards — اللوحات الأربع بمؤشراتها الاثنتين والعشرين).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [cost-anomaly-detection-specification.md](cost-anomaly-detection-specification.md) — D-112116 · قرار ADR-112121.
