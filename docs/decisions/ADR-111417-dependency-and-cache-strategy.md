# ADR-111417: استراتيجية الاعتماديات والكاش (Dependency and Cache Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111417 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§18.1 الكاش الخماسي وشروطه الستة (Cache Key Correctness · Lockfile Hash · Runtime Version · OS · Dependency Changes · Invalidation) — **والحرفية الحاكمة: "لا تعتمد على نجاح الاختبارات محلياً فقط؛ يجب التحقق من نجاحها في بيئة CI ممثلة للبيئة المستهدفة"** — والجسد: cache: pnpm فعلاً بci.yml + pnpm-lock frozen (سلف DEP-006 — REP-006 قاعدة 6) — و§26.

## بيان المشكلة (Problem)

أي كاش يُعتمد دون خداع إعادة الإنتاج؟

## محددات القرار (Decision Drivers)

الشروط الستة (صحة المفتاح والقفل والإبطال) · الحرفية (CI ممثلة إلزامياً) · الجسد (pnpm cache فعلاً) · سلاسل السلف (Frozen lockfile).

## البدائل (Options)

1. **كاش بلا شروط إبطال** — مرفوض: الشروط الستة صريحة — كاش قديم = نتائج كاذبة.
2. **الاكتفاء بالنجاح المحلي** — مرفوض: الحرفية صريحة ("لا تعتمد على نجاح الاختبارات محلياً فقط").
3. **بلا كاش** — مرفوض: الاعتماديات تعاد بكل تشغيل — بطء بلا مبرر (Excessive Test Duration نمطاً).

## القرار المقترح (Proposed Decision)

استراتيجية **الكاش-المفتاحي-الممثل**: pnpm cache القائم فعلاً معتمد نمطاً (مفتاحه من القفل المجمد — Lockfile Hash فعلاً) — والأنواع الأربعة الباقية بشروطها بقرار — وإعادة الإنتاج بتمثيل CI إلزامي (الحرفية) وتوثيق الاختلافات المعروفة (نمط سلاسل المحطة) — والاعتماديات frozen دائماً (سلف REP-006 — لا flip) — التفصيل: [D-111415](../engineering/development-environment/testing/automation/pipeline-performance.md).

## العواقب (Consequences)

إيجابية: سرعة بلا نتائج كاذبة — التمثيل مضمون. سلبية: بلا كاش موسع — التوسع بشروطه.

## المخاطر (Risks)

Environment Differences (§25) — "Environment Parity" والحرفية تعالجان.

## الأثر الأمني (Security Impact)

Dependency Integrity من العشرة — الكاش لا يعفين من القفل المجمد.

## الأثر التشغيلي (Operational Impact)

cache: pnpm الحي كما هو — أي توسع بشروطه الستة.

## الأثر على الاختبار (Testing Impact)

نتائج متقاربة محلياً وCI — معيار Reproducibility (TA-009).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111415](../engineering/development-environment/testing/automation/pipeline-performance.md).
