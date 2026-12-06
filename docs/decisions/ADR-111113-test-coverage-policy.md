# ADR-111113: سياسة تغطية الاختبارات (Test Coverage Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111113 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§12.1 الفئات الست و§12.2 الحوكمة السباعية والحرفيتان: **"Coverage لا يساوي Quality"** و**"يتم تحديد النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً"** — والجسد: Unit Tests حي (22 passed) + Architecture Tests منفذة فعلاً (فئة §12.1 كاملة) + API health/live + **صفر أدوات Coverage** (dev trio فقط — §20: فرض Coverage Thresholds محظور) — وArbitrary Coverage Thresholds (§19).

## بيان المشكلة (Problem)

أي سياسة تغطية تُعتمد بلا نسب اعتباطية؟

## محددات القرار (Decision Drivers)

الحرفيتان (النسب بعد القياس · لا اختبارات شكلية) · الفئات الست · الأسبقيات (Domain · Authorization · Financial/Governance) · §20.

## البدائل (Options)

1. **Threshold فوري (80% مثلاً)** — مرفوض: الحرفية صريحة ("بعد قياس المشروع") — Arbitrary Thresholds (§19) اختبارات شكلية.
2. **coverage.py الآن للقياس** — مرفوض: §20 (التثبيت والفرض محظوران) — القياس الأول بقرار.
3. **رفع الرقم باختبارات بلا قيمة** — مرفوض: القاعدة 3 صريحة ("عدم استهداف رفع الرقم عبر اختبارات بلا قيمة") — شكلية محض.

## القرار المقترح (Proposed Decision)

سياسة **القياس-الأول-والأسبقية**: الفئات الست إطار (Unit حي · Architecture حي · Integration/E2E ببيئة 11.1.12) — والقياس الأول (Line vs Branch — Baseline فعلي بقرار ADR-111113 بعد البوابة) يسبق أي Threshold — والThresholds تدريجية بقرار (القاعدة 6) ومنع التخفيض بلا مبرر وموافقة (القاعدة 7) — والأسبقية: Domain وAuthorization وFinancial/Governance Workflows (القاعدة 5) — التفصيل: [CQ-010](../engineering/development-environment/quality/test-coverage-governance.md).

## العواقب (Consequences)

إيجابية: لا شكلية — الجودة بالقيمة لا الرقم. سلبية: بلا نسب معلنة — القياس بقراره.

## المخاطر (Risks)

Arbitrary Coverage Thresholds (§19) — "بناء Baseline أولاً" تعالج حرفياً.

## الأثر الأمني (Security Impact)

الأولوية: Authorization وGovernance Workflows — التغطية أين الخطر.

## الأثر التشغيلي (Operational Impact)

لا عبء CI جديد — القياس بقرار ومع Thresholds لاحقاً.

## الأثر على الاختبار (Testing Impact)

الحزمة الحية (22 passed) الأساس — الفئات تتمم ببيئة 11.1.12.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-010](../engineering/development-environment/quality/test-coverage-governance.md).
