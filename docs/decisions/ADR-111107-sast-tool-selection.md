# ADR-111107: اختيار أداة SAST (SAST Tool Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111107 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§8.1 تعريف SAST و§8.2 المجالات العشرة و§8.3 المرشحون الأربعة (Semgrep · Bandit · CodeQL · ESLint Security Plugins) و**"الاختيار النهائي يعتمد على الترخيص، ودعم اللغات، والتكامل مع CI، والخصوصية، والتكلفة"** — والجسد: **صفر أدوات SAST** (.semgrep غائب · لا Bandit بpyproject · لا CodeQL workflow — فحص آلي) — و§20: تثبيت أدوات SAST وتشغيل Scans محظور.

## بيان المشكلة (Problem)

أي أداة SAST تُعتمد للنظامين؟

## محددات القرار (Decision Drivers)

المجالات العشرة · معايير الاختيار الخمسة (الترخيص · اللغات · CI · الخصوصية · التكلفة) · Critical الشبيه (Secret Exposure §19) · §20.

## البدائل (Options)

1. **Semgrep فوراً (Multi-language)** — مرفوض: §20 حصراً — التقييم الفعلي معلق.
2. **Bandit لPython + ESLint plugins للواجهة** — مرفوض: قرار مركّب بلا تجربة — يعارض الأداة-الواحدة حتى يثبت الحاجة.
3. **بلا SAST للأبد** — مرفوض: §8 صريح — Injection وDeserialization بلا رصد آلي.

## القرار المقترح (Proposed Decision)

اختيار **الأداة-بالمعايير-الخمسة**: بعد البوابة تقييم فعلي للمرشحين الأربعة (الترخيص · دعم اللغتين · التكامل مع ci.yml القائم · الخصوصية · التكلفة) — ويُعتمد أداة أو تركيبة مبررة بقرار معتمد — والمجالات العشرة قائمة تغطية الاختيار — والنتائج تمر حوكمة الفشل (§10.3 — تصنيف وتوثيق استثناءات — False Positive إرهاق §19) — والبوابة QG-06 بعده — التفصيل: [CQ-006](../engineering/development-environment/quality/security-scanning-strategy.md).

## العواقب (Consequences)

إيجابية: قرار SAST مبنى على المعايير لا الشعبية — البوابة جاهزة. سلبية: بلا رصد آلي للأنماط الخطرة الآن — الفجوة بقرارها المعلق.

## المخاطر (Risks)

False Positive Security Findings (§19) — "مراجعة النتائج وتوثيق الاستثناءات" تعالج.

## الأثر الأمني (Security Impact)

هذا القرار يفعّل QG-06 — Injection/Deserialization/Cryptography رصد.

## الأثر التشغيلي (Operational Impact)

Slow CI Pipeline (§19) — تقييم التكامل مع CI من المعايير.

## الأثر على الاختبار (Testing Impact)

SAST لا يعدل الاختبارات — الحزمة كما هي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-006](../engineering/development-environment/quality/security-scanning-strategy.md).
