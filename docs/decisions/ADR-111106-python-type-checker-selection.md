# ADR-111106: اختيار مدقق أنواع Python (Python Type Checker Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111106 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§7.3 المقارنة (Selection: **Evaluate — Evaluate**) ومحددات القرار السبعة (Django compatibility · Third-party type stubs · Existing codebase · Developer experience · CI execution time · False-positive rate · Maintainability) والحرفية: **"لا يتم اعتماد الأداة النهائية قبل تجربة ممثلة على الكود الفعلي"** — والجسد: **صفر أدوات فحص أنواع مثبتة** (dev trio فقط — §20: تثبيت mypy أو Pyright محظور) — وannotations القائمة بالبنية.

## بيان المشكلة (Problem)

أي مدقق أنواع Python يُعتمد ومتى؟

## محددات القرار (Decision Drivers)

الحرفية (تجربة ممثلة أولاً) · المحددات السبعة · الفجوة الحية (بلا مدقق) · §20.

## البدائل (Options)

1. **mypy فوراً (الأشهر)** — مرفوض: §20 (التثبيت محظور) + "لا يتم الاعتماد قبل تجربة ممثلة" حرفياً.
2. **Pyright فوراً (تكامل VS Code الأقوى)** — مرفوض: التقييم الفعلي معلق — والDjango stubs غير مقيَّمة.
3. **الاثنان معاً دائماً** — مرفوض: "عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر" (§7.1).

## القرار المقترح (Proposed Decision)

اختيار **الأداة-الواحدة-بالتجربة**: بعد البوابة تُجرب عينة ممثلة (modules أساسية + config/settings) بكل أداة — وتقييم المحددات السبعة فعلياً (أخص Django compatibility وFalse-positive rate على الكود الحي) — ويُعتمد واحد فقط بقرار معتمد — والفجوة الحالية موثقة (annotations بلا مدقق — مقبولة مؤقتاً) — التفصيل: [CQ-005](../engineering/development-environment/quality/type-safety-policy.md).

## العواقب (Consequences)

إيجابية: قرار مبنى على كود فعلي لا سمعة — الأداة الواحدة. سلبية: بلا فحص أنواع Python الآن — الفجوة بقرارها.

## المخاطر (Risks)

False Positive إرهاق (§19 الشبيه) — False-positive rate من المحددات صراحة.

## الأثر الأمني (Security Impact)

الأنواع تكشف أنماط عدم الأمان (Type Safety — CQ-004 الأهداف).

## الأثر التشغيلي (Operational Impact)

CI execution time من المحددات — لا إبطاء قبل القرار.

## الأثر على الاختبار (Testing Impact)

annotations الحالية صامتة بالحزمة — الحي كما هو.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-005](../engineering/development-environment/quality/type-safety-policy.md).
