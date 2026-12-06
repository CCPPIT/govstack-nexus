# Cloud Provider Evaluation Matrix — مصفوفة تقييم مزودي السحابة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة تقييم المزودين (D-112118 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112118 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق أبعاد ومصفوفة التقييم الاقتصادي للمزودين — بجرد فعلي — **"يجب تحديد الأوزان بعد الاتفاق على الأولويات، ولا ينبغي اختيار المزود بناءً على أقل سعر فقط"** (§20 حرفياً).

## النطاق

الأبعاد الأربعة عشرية · المصفوفة العشرية (TBD/Pending) · الحد الحرفي · الجسد.

## التفاصيل التقنية

### 1) أبعاد التقييم (§20 — الأربعة عشرية)

Compute Pricing · Database Pricing · Storage Pricing · Network Egress · Backup Pricing · Observability Pricing · AI Service Pricing · Regional Availability · Data Residency · Security Capabilities · Support Costs · Licensing · Contractual Commitments · Exit and Migration Costs.

### 2) المصفوفة (§20 — العشرية — الأوزان TBD والتقييم Pending)

| Dimension | Weight | Evaluation |
|---|---:|---|
| Cost Transparency | TBD | Pending |
| Compute Economics | TBD | Pending |
| Database Economics | TBD | Pending |
| Storage Economics | TBD | Pending |
| Network Economics | TBD | Pending |
| Security | TBD | Pending |
| Data Sovereignty | TBD | Pending |
| Reliability | TBD | Pending |
| Portability | TBD | Pending |
| Support | TBD | Pending |

### 3) الحد الحرفي والاتساق

- الأوزان بعد الاتفاق على الأولويات حرفياً — **وأقل سعر ليس معياراً حرفياً** — والسيادة (Data Residency/Data Sovereignty) بند التقييم الحاكم — اتساقاً مع "لا يوجد مزود معتمد حالياً" ([../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) — سلف D-111607 — لا flip) و"اختيار المنطقة أو المزود يجب أن يراعي سيادة البيانات الحكومية والقوانين المحلية" (resilience — D-112018/D-112023 — لا flip).
- **"اختيار Cloud Provider نهائياً" حرفياً خارج النطاق §32** — **Cloud Provider: NOT SELECTED** (حالة ختامية — D-112125).

### 4) الجسد الفعلي

**صفر تقييم فعلي** (لا مزود ولا عروض تجارية — و"اعتماد أسعار أو عروض تجارية غير موثقة" حرفياً خارج النطاق §32 — فحص آلي) — والأبعاد والمصفوفة جاهزة عند أول تقييم معتمد (Gate 6 Provider Economics).

## الاعتماديات

[../engineering/infrastructure/cloud-provider-evaluation.md](../engineering/infrastructure/cloud-provider-evaluation.md) — سلف D-111607 (لا flip) · [cloud-portability-cost-assessment.md](cloud-portability-cost-assessment.md) — D-112119 (AC-19 — Portability) · [finops-risk-register.md](finops-risk-register.md) — D-112124 (R-112109 Vendor Lock-in).

## معايير القبول

AC-18 (إعداد Cloud Provider Evaluation Matrix — الأبعاد الأربعة عشرية والمصفوفة العشرية TBD/Pending).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [../resilience/data-sovereignty-assessment.md](../resilience/data-sovereignty-assessment.md) — D-112023 · قرار ADR-112118.
