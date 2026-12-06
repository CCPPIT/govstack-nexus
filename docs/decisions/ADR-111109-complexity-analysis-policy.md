# ADR-111109: سياسة تحليل التعقيد (Complexity Analysis Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111109 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§9.1 المقاييس الثمانية (Cyclomatic · Cognitive · Duplication · Maintainability · Function Length · Coupling · Cycles · Dead Code) والقواعد السبع والحرفية: **"لا ينبغي فرض حدود رقمية عشوائية قبل تحليل Codebase وتحديد Baseline"** — والجسد: الفاحصان المعماريان يقيسان Coupling/Cycles فعلاً + ruff F (Dead Code جزئياً) — وصفر أدوات complexity مخصصة — و§20.

## بيان المشكلة (Problem)

أي سياسة تعقيد تُعتمد بلا أرقام اعتباطية؟

## محددات القرار (Decision Drivers)

الحرفية (Baseline أولاً) · المقاييس الثمانية · Architecture Rule Overreach (§19) · الجسد المنفذ · §20.

## البدائل (Options)

1. **حدود فورية (CC<=10 مثلاً)** — مرفوض: الحرفية صريحة ("قبل تحليل Codebase") — أرقام اعتباطية.
2. **أداة complexity الآن** — مرفوض: §20 (التثبيت محظور) — القياس الأول بقرار.
3. **بلا مراقبة تعقيد للأبد** — مرفوض: §9 صريح ("يجب مراقبة التعقيد بدلاً من عدد الأسطر فقط").

## القرار المقترح (Proposed Decision)

سياسة **القياس-أولاً-ثم-الحدود**: القياس الأول (Baseline فعلي بالأداة المناسبة — بقرار معتمد) يسبق أي Threshold — والحدود "مرتبطة بمخاطر حقيقية" (§19) — والمقيس فعلاً الآن (Coupling/Cycles بالفاحصين + F401/F841) معيار مستمر — والاستثناءات المعمارية توثق بالسجل (قاعدة 7) — التفصيل: [CQ-007](../engineering/development-environment/quality/complexity-maintainability-policy.md).

## العواقب (Consequences)

إيجابية: لا حظر اعتباطي — Baseline واقعي مضمون. سلبية: بلا مقاييس كاملة الآن — القياس بقرار.

## المخاطر (Risks)

Architecture Rule Overreach (§19) — "فرض قواعد مرتبطة بمخاطر حقيقية" تعالج.

## الأثر الأمني (Security Impact)

الكود المعقد يخفي الأنماط الخطرة — التعقيد مقاومة أمنية غير مباشرة.

## الأثر التشغيلي (Operational Impact)

الفاحصان القائمان بلا عبء — الأداة بقرار.

## الأثر على الاختبار (Testing Impact)

ruff select F القائم نمط Dead Code — مستمر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-007](../engineering/development-environment/quality/complexity-maintainability-policy.md).
