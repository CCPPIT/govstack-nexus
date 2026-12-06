# ADR-111410: حوكمة التغطية للأتمتة (Coverage Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111410 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§12.3 الستية والحرفية الحاكمة: **"Code Coverage لا تثبت صحة النظام، ولا تعني أن جميع حالات الاستخدام قد تم اختبارها"** — والتمييز الخماسي (Line · Branch · Function · Statement · Mutation Results) — والجسد: Coverage.py غير مثبت (فحص آلي — §26: إنشاء تقارير Coverage فعلية محظور) — وسلف الثلاثية (CQ-010 · D-111211 — Baseline أولاً — لا flip).

## بيان المشكلة (Problem)

أي حوكمة تغطية تُعتمد بمسار الأتمتة بلا شكلية؟

## محددات القرار (Decision Drivers)

الحرفية (Coverage ليست صحة) · الستية (Baseline أولاً ثم منع الانخفاض ثم الرفع التدريجي) · QG-010 "Evaluate" (لا Block قبل Baseline) · §26.

## البدائل (Options)

1. **Threshold فوري** — مرفوض: السلف صريح ("النسب بعد قياس المشروع") — Arbitrary Thresholds.
2. **Coverage Block فوري** — مرفوض: QG-010 "Evaluate" حرفياً — التحويل بقرار بعد Baseline.
3. **بلا قياس للأبد** — مرفوض: Stage 12 (Coverage Reporting — Must) — القياس هدف معلن.

## القرار المقترح (Proposed Decision)

حوكمة **التغطية-التدريجية-المرتّبة**: الستية مسار معتمد (قياس → مناطق حرجة → Baseline → منع الانخفاض دون مبرر → رفع تدريجي → جودة الاختبارات لا النسبة) — والتمييز الخماسي معيار التقارير — وQG-010 نمط Evaluate حتى Baseline ثم Block بقرار معتمد — والأداة (Coverage.py نمطاً) بقرارها (§26) — التفصيل: [D-111409](../engineering/development-environment/testing/automation/quality-gates-policy.md).

## العواقب (Consequences)

إيجابية: سلسلة حوكمة متسقة عبر ثلاث مراحل — لا شكلية. سلبية: بلا نسب معلنة — القياس بقراره.

## المخاطر (Risks)

Weak Coverage (§25) — "Coverage Baseline" تعالج حرفياً.

## الأثر الأمني (Security Impact)

المناطق الحرجة أولاً (Authorization — سلفاً).

## الأثر التشغيلي (Operational Impact)

لا عبء CI — القياس بقرار ومع Thresholds لاحقاً.

## الأثر على الاختبار (Testing Impact)

الجودة بالقيمة — "لا استهداف رفع الرقم" (سلفاً).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111409](../engineering/development-environment/testing/automation/quality-gates-policy.md).
