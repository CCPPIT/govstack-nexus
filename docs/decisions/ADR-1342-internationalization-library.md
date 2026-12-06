# ADR-1342: مكتبة التعريب (Internationalization Library)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1342 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§4: "Internationalization — i18next Ecosystem — Multilingual Support" — **والقائم**: packages/i18n (locales ar/en ×3 namespaces + config/messages/utilities + 9 اختبارات) + middleware الكشف (كوكي→ترويسة→العربية الافتراضية) + [locale] routing — والمكتبة غير مثبتة كحزمة عرض.

## بيان المشكلة (Problem)

أي مكتبة عرض تُعتمد فوق البنية القائمة وكيف تبقى RTL كاملة؟

## محددات القرار (Decision Drivers)

i18next المرشحة §4 · البنية القائمة المتوافقة · الحرفية الفاصلة §11 (RTL الكامل) · §24.

## البدائل (Alternatives)

1. **تثبيت i18next الآن** — مرفوض: §24 — المكتبة ببوابة §9.3.
2. **next-intl بدلاً منها** — مرفوض مؤقتاً: تقييم يتطلب التوافق مع [locale]+middleware القائمة — القرار بالمراجعة.
3. **بناء طبقة عرض داخلية كاملة** — مرفوض: Overengineering (§23) والبنية القائمة جاهزة لمكتبة ناضجة.

## القرار المقترح (Proposed Decision)

بنية i18n المركزية القائمة هي العقد الداخلي (locales + namespaces + config + utilities) — ومكتبة العرض (الأرجح i18next Ecosystem وفق §4) تعتمد بعد مراجعة توافقها مع App Router [locale] والـmiddleware القائمين — RTL الكامل (تخطيط/أيقونات/جداول/تنقل) معيار القبول الحرفي — التفصيل: [FE-010](../engineering/development-environment/frontend/internationalization-specification.md).

## العواقب (Consequences)

إيجابية: قرار مبني على بنية قائمة مثبتة (9 اختبارات). سلبية: بلا مكتبة الآن — الاستهلاك عبر البنية الحالية.

## المخاطر (Risks)

RTL Inconsistency (High) — الحرفية الفاصلة ومعيار القبول يعالجان.

## الأثر الأمني (Security Impact)

لا أسرار بمصادر الترجمة — مفاتيح حكومة بالسجل.

## الأثر التشغيلي (Operational Impact)

الافتراضي العربي قائم — التوسعة للغات جديدة بقرار.

## الأثر على الاختبار (Testing Impact)

9 اختبارات i18n حية — سيناريوا RTL/LTR بقرار الاختبار (ADR-1345).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-010](../engineering/development-environment/frontend/internationalization-specification.md).
