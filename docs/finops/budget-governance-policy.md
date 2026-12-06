# Budget Governance Policy — سياسة حوكمة الميزانيات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة الميزانيات (D-112114 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112114 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق هيكل الميزانيات ودورة حياتها وضوابطها — بجرد فعلي — **"يجب أن تكون التنبيهات منفصلة عن إجراءات إيقاف الخدمات. أي إيقاف تلقائي يحتاج إلى سياسة معتمدة وتحليل أثره على الخدمات الحكومية"** (§16.3 حرفياً).

## النطاق

المستويات الثمانية · دورة الحياة الثمانية · الضوابط السبعة · الحد الحرفي · الجسد.

## التفاصيل التقنية

### 1) هيكل الميزانية (§16.1 — المستويات الثمانية)

Organization Budget · Project Budget · Environment Budget · Service Budget · Team Budget · Tenant Budget · AI Budget · Infrastructure Budget — و**"إعداد ميزانية ملفية فعلية" حرفياً خارج النطاق §32** (البنية توثيقية بلا ميزانية معتمدة — Budget: NOT APPROVED).

### 2) دورة الحياة (§16.2 — الثماني)

Budget Proposal → Cost Estimation → Financial Review → Budget Approval → Resource Allocation → Cost Monitoring → Variance Analysis → Budget Adjustment.

### 3) الضوابط (§16.3 — السبعة)

Budget Thresholds · Spending Alerts · Forecast Alerts · Resource Approval · Unused Resource Detection · Unexpected Cost Detection · Monthly Cost Review.

### 4) الحد الحرفي

- **التنبيهات منفصلة عن إيقاف الخدمات حرفياً** — لا إيقاف تلقائي بلا سياسة معتمدة وتحليل أثر — اتساقاً مع "كل إجراء يجب أن يكون مصرحاً به" (سلف — D-111912 — لا flip) و"أي إيقاف موارد فعلية" خارج النطاق §32 حرفياً.
- الضوابط تصورية (لا تنبيهات فعلية بلا Billing Integration — خارج النطاق §32).

### 5) الجسد الفعلي

**Budget: NOT APPROVED** (صفر ميزانيات — لا Org ولا Project ولا غيرها — فحص آلي) — والبنية الثمانية جاهزة عند أول Billing Integration معتمد (Gate 4).

## الاعتماديات

[environment-cost-policy.md](environment-cost-policy.md) — D-112113 (AC-13) · [cost-forecasting-specification.md](cost-forecasting-specification.md) — D-112115 · [finops-risk-register.md](finops-risk-register.md) — D-112124 (R-112101 Budget Governance · R-112111 Alert Testing).

## معايير القبول

AC-14 (توثيق Budget Governance — المستويات الثمانية والدورة الثمانية والضوابط السبعة والحد الحرفي).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [finops-dashboard-specification.md](finops-dashboard-specification.md) — D-112121 · قرار ADR-112114.
