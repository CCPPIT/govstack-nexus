# ADR-112107: تأجيل استراتيجية تكلفة المعالجة (Compute Cost Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112107 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المجالات العشرية والاستراتيجيات الست — **"لا يتم اعتماد Scale-to-Zero للخدمات التي تتطلب توافراً مستمراً أو زمناً منخفضاً للاستجابة دون تحليل أثر ذلك"** — و**"تفعيل Autoscaling" حرفياً خارج النطاق §32** — والجسد الحي: نسخة واحدة لكل خدمة (compose).

## بيان المشكلة (Problem Statement)

هل تُعتمد استراتيجيات Compute قبل بيانات استخدام؟

## محددات القرار (Decision Drivers)

الحرفية (Scale-to-Zero محكوم) · خارج النطاق (Autoscaling وResource Quotas — §32 حرفياً) · الجسد (نسخة واحدة) · Gate 3/7.

## البدائل (Options Considered)

1. **تفعيل Autoscaling فوراً** — مرفوض: "تفعيل Autoscaling" حرفياً خارج النطاق §32.
2. **Scale-to-Zero للخدمات الحية** — مرفوض: "لا يتم اعتماد Scale-to-Zero للخدمات التي تتطلب توافراً مستمراً" حرفياً.
3. **توثيق الاستراتيجيات وتأجيل التفعيل** — مقبول: التفعيل بعد بيانات استخدام معتمدة.

## القرار (Decision) والمسوغة (Rationale)

توثيق استراتيجيات Compute (الست) — وتأجيل Autoscaling وScale-to-Zero بعد تحليل أثر معتمد — التفصيل: [../finops/compute-cost-optimization-specification.md](../finops/compute-cost-optimization-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا إيقاف موارد بلا تحليل — التوافر محفوظ. سلبية: بلا تحسين فعلي — التكلفة توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — compose كما هو — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/compute-cost-optimization-specification.md](../finops/compute-cost-optimization-specification.md).
