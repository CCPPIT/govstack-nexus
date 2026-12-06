# ADR-112108: تأجيل استراتيجية تكلفة قواعد البيانات (Database Cost Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112108 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المحركات الثمانية والتحسين التسعي — **"لا ينبغي زيادة حجم قاعدة البيانات تلقائياً لمعالجة مشكلة قد يكون سببها Query غير فعّال أو Index مفقود أو تصميم بيانات غير مناسب. يجب قياس السبب أولاً ثم اختيار الحل"** — و**"تغيير Database Sizing" حرفياً خارج النطاق §32** — والجسد الحي: nexus-postgres بvolumes dev.

## بيان المشكلة (Problem Statement)

هل يُكبر حجم قاعدة البيانات علاجاً افتراضياً؟

## محددات القرار (Decision Drivers)

الحرفية (قياس السبب أولاً) · خارج النطاق (Sizing — §32 حرفياً) · Replication لا flip (سلف 11.1.20) · Gate 3.

## البدائل (Options Considered)

1. **توسعة تلقائية للأداء** — مرفوض: "لا ينبغي زيادة حجم قاعدة البيانات تلقائياً" حرفياً.
2. **تغيير Database Sizing** — مرفوض: حرفياً خارج النطاق §32.
3. **قياس السبب أولاً** — مقبول: الحرفية المعلنة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد استراتيجية Database Cost (المحركات والتحسين التسعي) توثيقياً — وقياس السبب أولاً قاعدة ملزمة — وSizing مؤجل — التفصيل: [../finops/database-cost-optimization-specification.md](../finops/database-cost-optimization-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا حلول أعراض تخفي التسبب الفعلي. سلبية: بلا تحسين فعلي — الأداء توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — nexus-postgres كما هو — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/database-cost-optimization-specification.md](../finops/database-cost-optimization-specification.md).
