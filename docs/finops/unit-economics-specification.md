# Unit Economics Specification — مواصفة اقتصاديات الوحدة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اقتصاديات الوحدة (D-112117 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112117 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق مقاييس تكلفة الوحدة التشغيلية — بجرد فعلي — **"يجب توحيد تعريف المقام والفترة الزمنية حتى تكون المؤشرات قابلة للمقارنة"** (§19 حرفياً).

## النطاق

المقاييس السبعة · قواعد المقام · الاتساق.

## التفاصيل التقنية

### 1) المقاييس المقترحة (§19 — السبعة)

| Metric | Formula |
|---|---|
| Cost per Tenant | Allocated Cost / Tenants |
| Cost per Active User | Allocated Cost / Active Users |
| Cost per API Request | API Cost / Requests |
| Cost per Workflow | Workflow Cost / Workflows |
| Cost per AI Task | AI Cost / Completed Tasks |
| Cost per GB Stored | Storage Cost / GB |
| Cost per Successful Deployment | Deployment Cost / Successful Deployments |

### 2) قواعد المقام

- توحيد تعريف المقام والفترة الزمنية حرفياً — والمقامات (Active Users · Service Usage · Workflows · Completed Tasks · Successful Deployments) بتعريفات معتمدة قبل المقارنة (اتساقاً مع §7.3 — D-112106 حرفياً).
- Unit Cost Trend بمؤشر تغير تكلفة الوحدة (D-112122 — KPI) — والوفورات مقابل Baseline موثق حرفياً (§24).

### 3) الجسد الفعلي

**صفر مقاييس فعلية** (لا Tenants ولا Active Users ولا Deployments مسجلة — فحص آلي — والبُنيان الحيان الوحيدان: compose ×1 وci.yml) — والجاهزية عند أول بيانات معتمدة (Gate 5 Forecasting and Unit Economics).

## الاعتماديات

[multi-tenant-cost-model.md](multi-tenant-cost-model.md) — D-112106 (المعادلات المشتركة) · [cost-forecasting-specification.md](cost-forecasting-specification.md) — D-112115 · [finops-kpi-catalog.md](finops-kpi-catalog.md) — D-112122.

## معايير القبول

AC-17 (توثيق Unit Economics — المقاييس السبعة وقواعد المقام الحرفية).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [finops-dashboard-specification.md](finops-dashboard-specification.md) — D-112121 · قرار ADR-112117.
