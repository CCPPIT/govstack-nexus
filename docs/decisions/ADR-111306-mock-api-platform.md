# ADR-111306: منصة Mock API (Mock API Platform)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111306 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§9.1 القدرات العشر — و§9.2 الأدوات السبعة (WireMock · MockServer · Prism · MSW · pytest-mock · respx · responses) والحرفية الحاكمة: **"يجب اختيار الأدوات وفق طبيعة التكامل، وعدم استخدام Mock Server منفصل لكل خدمة دون مبرر"** — و§9.3 الحالات العشر والحرفية: **"هذه أمثلة اختبارية، ويجب تحديد الاستجابات الفعلية وفق API Contracts"** — والجسد: صفر Mock APIs فعلية (فحص آلي — §27: التثبيت محظور).

## بيان المشكلة (Problem)

أي منصة Mock تُعتمد بلا تشتت؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا خوادم متعددة بلا مبرر · العقود مصدر الاستجابات) · القدرات العشر · سلف العقود (OpenAPI-أولاً — ADR-111208) · §27.

## البدائل (Options)

1. **Mock Server لكل خدمة** — مرفوض: الحرفية صريحة ("عدم استخدام Mock Server منفصل لكل خدمة دون مبرر").
2. **استجابات بلا عقود** — مرفوض: "يجب تحديد الاستجابات الفعلية وفق API Contracts" — والعقود قائمة فعلاً.
3. **بلا منصة للأبد** — مرفوض: §8.1 صريح — التكاملات المستقبلية تحتاجها.

## القرار المقترح (Proposed Decision)

منصة **موحدة-قائمة-العقود**: أداة واحدة (أو مكتبات الاختبار المضمنة pytest-mock/responses نمطاً) تخدم القدرات العشر — والمرجح نمطاً OpenAPI-Based (Prism) اتساقاً مع قرار العقود السلفي — والاختيار النهائي بقرار معتمد (Tool Selection: PENDING EVALUATION — D-111318) — والاستجابات الفعلية من العقود الحية حصراً — التفصيل: [D-111307](../engineering/development-environment/testing/integration/mock-api-specification.md).

## العواقب (Consequences)

إيجابية: لا تشتت — منصة واحدة محكومة بالعقود. سلبية: بلا منصة الآن — التأجيل مقصود.

## المخاطر (Risks)

Too Many Mock Services (§26) — "Shared Simulation Strategy" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Authentication/Rate Limit Simulation ضمن القدرات — والرفض من Backend (D-111209).

## الأثر التشغيلي (Operational Impact)

صفر خوادم الآن — التشغيل بقرار البروفايلات.

## الأثر على الاختبار (Testing Impact)

الحالات العشر إطار قبول المنصة — لا ازدواج مع العقود.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111307](../engineering/development-environment/testing/integration/mock-api-specification.md).
