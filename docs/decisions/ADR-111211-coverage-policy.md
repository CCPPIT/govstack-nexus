# ADR-111211: سياسة التغطية (Coverage Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111211 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§2.2 الناتج 11 (قياس Test Coverage) والسلف CQ-010 ("Coverage لا يساوي Quality" · "النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً" · Baseline أولاً) — والجسد: **Coverage.py غير مثبت** (dev trio فقط — فحص آلي — §27: فرض Thresholds وإنشاء التكوينات محظور) — والناتج الحي: نتائج الاختبارات موثقة (Evidence §28).

## بيان المشكلة (Problem)

أي سياسة تغطية تُعتمد بلا شكلية؟

## محددات القرار (Decision Drivers)

السلف CQ-010 كاملاً (لا flip) · §27 (فرض Coverage Thresholds محظور) · المبادئ (Business Risk أولاً) · الجسد (لا أداة).

## البدائل (Options)

1. **Threshold فوري** — مرفوض: السلف صريح ("بعد قياس المشروع") — Arbitrary Thresholds (§19 سلفاً).
2. **coverage.py الآن** — مرفوض: §27 (التثبيت محظور) — القياس بقرار.
3. **بلا قياس للأبد** — مرفوض: §2.2 (11) صريح — قياس التغطية ناتج معتمد.

## القرار المقترح (Proposed Decision)

سياسة **القياس-الأول-الرشيد**: Coverage.py (المرشح المعتمد بmatrix §22) بقرار معتمد بعد البوابة — والقياس الأول Baseline (Line vs Branch) — والThresholds تدريجية بقرار (بعد Baseline) — والأولوية: Domain وAuthorization وFinancial/Governance (السلف) — ومنع التخفيض بلا مبرر وموافقة (السلف) — و"عدم استهداف رفع الرقم عبر اختبارات بلا قيمة" (السلف) — التفصيل: [D-111202](../engineering/development-environment/testing/testing-strategy.md).

## العواقب (Consequences)

إيجابية: سلسلة حوكمة تغطية متسقة عبر مرحلتين — بلا شكلية. سلبية: بلا نسب معلنة — القياس بقراره.

## المخاطر (Risks)

Arbitrary Coverage Thresholds (سلفاً §19) — "بناء Baseline أولاً" تعالج.

## الأثر الأمني (Security Impact)

الأولوية Authorization — التغطية أين الخطر (سلفاً).

## الأثر التشغيلي (Operational Impact)

لا عبء CI — القياس بقرار ومع Thresholds لاحقاً.

## الأثر على الاختبار (Testing Impact)

الجودة بالقيمة — الاختبارات الحية ذات القيمة نمطاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111202](../engineering/development-environment/testing/testing-strategy.md).
