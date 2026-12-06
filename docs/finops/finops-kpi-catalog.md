# FinOps KPI Catalog — فهرس مؤشرات FinOps

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس المؤشرات (D-112122 — §24) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112122 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق مؤشرات FinOps الأحد عشر وقواعد القياس — بجرد فعلي — **"يجب قياس الوفورات مقابل Baseline موثق، مع منع احتساب خفض التكلفة الذي يضر بمستوى الخدمة على أنه نجاح"** (§24 حرفياً).

## النطاق

المؤشرات الأحد عشر · قواعد Baseline · الجسد.

## التفاصيل التقنية

### 1) المؤشرات (§24 — الأحد عشر)

| KPI | Purpose |
|---|---|
| Total Cloud Spend | إجمالي الإنفاق |
| Budget Variance | الفرق عن الميزانية |
| Forecast Accuracy | دقة التوقع |
| Cost per Tenant | تكلفة الحكومة |
| Cost per Active User | تكلفة المستخدم |
| Idle Resource Rate | الموارد غير المستخدمة |
| Resource Utilization | كفاءة الاستخدام |
| Cost Allocation Coverage | نسبة التكلفة المصنفة |
| Anomaly Detection Time | سرعة اكتشاف الارتفاع |
| Optimization Savings | الوفورات المحققة |
| Unit Cost Trend | تغير تكلفة الوحدة |

### 2) قواعد القياس

- **Baseline موثق شرط الوفورات حرفياً** — وخفض يضر بمستوى الخدمة **ليس نجاحاً حرفياً** — اتساقاً مع "Reliability Must Not Be Sacrificed for Savings" (§34 — D-112120) وOver-Optimization Critical (R-112105).
- المؤشرات التحليلية بمقامات موحدة معتمدة قبل المقارنة (D-112117 — §19 حرفياً) — وAnomaly Detection Time يتصل بـAC-16 (D-112116 — التدفق الثماني).

### 3) الجسد الفعلي

**صفر قياس فعلي** (لا بيانات إنفاق ولا Baseline — فحص آلي — §32 يحظر) — والفهرس جاهز عند Gate 5 Forecasting and Unit Economics.

## الاعتماديات

[unit-economics-specification.md](unit-economics-specification.md) — D-112117 · [cost-optimization-governance.md](cost-optimization-governance.md) — D-112120 · [cost-anomaly-detection-specification.md](cost-anomaly-detection-specification.md) — D-112116 (AC-16).

## معايير القبول

AC-22 (تحديد KPIs — الأحد عشر وقاعدة Baseline الحرفية).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [finops-dashboard-specification.md](finops-dashboard-specification.md) — D-112121 · قرار ADR-112117.
