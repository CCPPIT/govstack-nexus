# Cost Forecasting Specification — مواصفة توقع التكاليف

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | توقع التكاليف (D-112115 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112115 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق نموذج توقع التكاليف ومدخلاته — بجرد فعلي — **"يجب تسجيل الافتراضات ومصدر بياناتها؛ لا يجوز تقديم توقع مالي بوصفه رقماً مضموناً"** (§17 حرفياً).

## النطاق

المدخلات التسعية · المعادلة · الحد الحرفي · الجسد.

## التفاصيل التقنية

### 1) مدخلات التوقع (§17 — التسعية)

Historical Spending · Active Tenants · Active Users · API Requests · Storage Growth · AI Usage · Integration Volume · Infrastructure Scaling · Regional Expansion.

### 2) المعادلة (§17)

`ForecastCost = FixedCost + VariableCost + GrowthCost` — حيث FixedCost تكاليف الخدمات الأساسية وVariableCost التكاليف المرتبطة بالاستخدام وGrowthCost التكلفة المتوقعة للتوسع — **مثال توضيحي حرفي** وليس نموذجاً معتمداً.

### 3) الحد الحرفي

- الافتراضات ومصادر بياناتها تُسجل حرفياً — **ولا توقع مالي برقم مضمون حرفياً** — ودقة التوقع بمؤشر Forecast Accuracy (D-112122) بBaseline موثق (§24 حرفياً).
- صحة التوقع تتحقق مقابل بيانات فعلية عند وجودها — وR-112110 (Inaccurate Cost Forecasting — Medium) بMitigation "Forecast Validation" حرفياً (D-112124).

### 4) الجسد الفعلي

**صفر توقعات فعلية** (لا Historical Spending — لا بيانات فوترة ولا مستأجرين — فحص آلي — §32 يحظر) — والمدخلات والمعادلة جاهزة عند أول بيانات معتمدة (Gate 5).

## الاعتماديات

[budget-governance-policy.md](budget-governance-policy.md) — D-112114 · [unit-economics-specification.md](unit-economics-specification.md) — D-112117 · [finops-kpi-catalog.md](finops-kpi-catalog.md) — D-112122.

## معايير القبول

AC-15 (تحديد Cost Forecasting Model — المدخلات التسعية والمعادلة والحد الحرفي).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [finops-dashboard-specification.md](finops-dashboard-specification.md) — D-112121 · قرار ADR-112115.
