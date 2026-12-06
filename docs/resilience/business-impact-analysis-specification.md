# مواصفة تحليل أثر الأعمال — Business Impact Analysis Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة BIA (D-112002 — §4) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق تحليل تأثير تعطل الخدمات — والحرفية الحاكمة: **"ليست كل الوظائف متساوية في الأولوية؛ يجب تحديد أهمية كل وظيفة من خلال Business Impact Analysis"** — بجرد فعلي.

## النطاق

أهداف BIA التسعة · مصفوفة BIA · الجسد.

## التفاصيل التقنية

### 1) أهداف BIA (§4.1 — التسعة)

Critical Business Services · Service Dependencies · Maximum Tolerable Downtime · Financial Impact · Operational Impact · Legal and Regulatory Impact · Reputational Impact · Data Loss Impact · Recovery Priorities.

### 2) مصفوفة BIA (§4.3 — الحادية عشرية)

Service ID · Business Owner · Technical Owner · Business Function · Dependencies · Criticality · Maximum Downtime · Data Sensitivity · Recovery Priority · Alternative Process — لكل خدمة — والتصنيف المعلن بالكتالوج (D-112003) — **"هذا تصنيف أولي مقترح، ويجب التحقق منه مع أصحاب الأعمال والجهات الحكومية"** (§4.2 حرفياً — بكتالوج D-112003).

### 3) الجسد والاتساق

**والجسد الحي**: صفر تحليلات BIA منفذة (لا مالكي خدمات فعليين — الفريق التصوري — فحص آلي — Gate 1 Business Impact Approval — §32) — والاتساق السلفي ("هذه مصفوفة تخطيطية أولية، ويجب اعتماد تعريفات الاحتمالية والتأثير وحدود التصعيد رسمياً" — D-111807 نمطاً — و"لا يتم تحديد قيم نهائية دون تحليل أهمية الخدمات والبيانات وتكلفة الاستعادة ومتطلبات العملاء الحكوميين" — D-111615 سلفاً — لا flip — التطابق الموضوعي).

## الاعتماديات

[business-continuity-architecture.md](business-continuity-architecture.md) — D-112001 · [critical-business-services-catalog.md](critical-business-services-catalog.md) — D-112003 · قرار ADR-112002.

## معايير القبول

AC-03 (توثيق Business Impact Analysis) — التسعة والمصفوفة بالحرفية والجسد التصوري.

## المراجع

- [service-dependency-matrix.md](service-dependency-matrix.md) — D-112004 · [../engineering/infrastructure/disaster-recovery-plan.md](../engineering/infrastructure/disaster-recovery-plan.md) — السلف · قرار ADR-112002.
