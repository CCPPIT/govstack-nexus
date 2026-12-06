# مصفوفة متطلبات RTO وRPO — RTO and RPO Requirements Matrix

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة RTO/RPO (D-112005 — §5 و§6) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق منهجية أهداف التعافي الزمنية — والحرفيات الحاكمة — بجرد فعلي.

## النطاق

طبقات RTO الخمسية · طبقات RPO الخمسية · الفرق · الحرفيات.

## التفاصيل التقنية

### 1) طبقات RTO (§5.1) وRPO (§6.1)

RTO: Tier 0 (Near-zero target — خدمات شديدة الحيوية) · Tier 1 (Up to 1 hour) · Tier 2 (Up to 4 hours) · Tier 3 (Up to 24 hours) · Tier 4 (More than 24 hours) — RPO: Tier 0 (Near-zero target — بيانات شديدة الحساسية) · Tier 1 (Up to 15 minutes) · Tier 2 (Up to 1 hour) · Tier 3 (Up to 24 hours) · Tier 4 (Up to 48 hours) — والفرق (§6.2 — كم يستغرق استعادة الخدمة مقابل كم من البيانات يمكن أن نفقد) والمثال المعلن (Database Failure · RTO 2 Hours · RPO 15 Minutes — **"وفقاً لقدرات الحل المعتمد"**).

### 2) الحرفيات والاتساق

**"هذه أهداف تصميمية توضيحية وليست SLA معتمدة"** — **"القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية"** — **والحرفية المعلنة: "RTO and RPO must be business-driven, not arbitrarily selected"** — متسقة حرفياً مع السلفي ("لا يتم تحديد قيم نهائية دون تحليل أهمية الخدمات والبيانات وتكلفة الاستعادة ومتطلبات العملاء الحكوميين" — D-111615 — لا flip — التطابق الموضوعي).

### 3) الجسد

**صفر قيم RTO/RPO معتمدة** (RTO/RPO: PENDING BUSINESS APPROVAL ختامياً — Gate 2 — §32 — فحص آلي) — و"مثال" المعلن "مثال" تعليمي حرفياً — والطبقات إطار تقييمي عند BIA المعتمد.

## الاعتماديات

[business-impact-analysis-specification.md](business-impact-analysis-specification.md) — D-112002 · [../engineering/infrastructure/disaster-recovery-plan.md](../engineering/infrastructure/disaster-recovery-plan.md) — D-111615 · قرار ADR-112004 وADR-112005.

## معايير القبول

AC-05 (تحديد منهجية RTO) وAC-06 (تحديد منهجية RPO) — الطبقات والحرفيات بالجسد التصوري.

## المراجع

- [business-continuity-plan-template.md](business-continuity-plan-template.md) — D-112006 · [../engineering/infrastructure/backup-recovery-strategy.md](../engineering/infrastructure/backup-recovery-strategy.md) — السلف · قرارا ADR-112004 وADR-112005.
