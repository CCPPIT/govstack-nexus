# ADR-1428: استراتيجية Docker Compose (Docker Compose Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1428 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§13.3 الحرفية الحاكمة: **"يمكن استخدام Docker Compose لتشغيل مجموعة الخدمات المحلية عندما يكون ذلك مناسباً... لكن لا يتم اعتماد Docker Compose كخيار نهائي قبل مراجعة Phase 11.1.7"** — **والقائم**: compose كامل (الخدمات الخمس · volumes ×2 · healthchecks ×2 · env_file · شبكة المشروع) من مراحل معتمدة (REP-009) — و§24: Docker Compose Creation NOT AUTHORIZED — والمرحلة القادمة 11.1.7 Containerization (§26 حرفياً).

## بيان المشكلة (Problem)

هل Docker Compose الخيار النهائي للتنسيق المحلي، وبأي نطاق تعديل؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (المرجع الحرفي ل11.1.7) · الفوائد الخمس المعلنة · القائم الحي الكامل · §24 · قرار ADR-1381/1382 (الاستضافة المحلية — Docker أساساً).

## البدائل (Alternatives)

1. **إعلان Compose نهائياً الآن** — مرفوض: الحرفية صريحة (قبل مراجعة 11.1.7) — القرار بتلك المرحلة.
2. **استبدال Compose بأداة أخرى (k8s محلياً)** — مرفوض: Overengineering صريح + بلا حاجة.
3. **إلغاء Compose** — مرفوض: يهدم REP-009 المعتمد والجسد الحي.

## القرار المقترح (Proposed Decision)

Compose **الترشيح المعلن المجمَّد**: القائم يعمل كما هو (بلا تعديل — §24) — والحسم النهائي (نهائية الأداة · تعديلات الربط · الحدود · healthchecks المتبقية) برهان مراجعة **11.1.7** حرفياً — وهذا القرار سلف تنسيقي لقرار 11.1.7 لا حاسم مكانه — التفصيل: [LS-011](../engineering/development-environment/local-services/lifecycle-specification.md).

## العواقب (Consequences)

إيجابية: الجسد الحي يبقى — الحرفية محترمة حرفياً. سلبية: القرار النهائي معلق حرفياً بمرحلة قادمة — موثق بوضوح.

## المخاطر (Risks)

Local Environment Drift (Medium) — التجميد حتى 11.1.7 يعالج.

## الأثر الأمني (Security Impact)

المراجعة الشاملة (الربط · الصور · الصلاحيات) برهان 11.1.7 — بلا قرارات متسرعة.

## الأثر التشغيلي (Operational Impact)

أمرا up/down حيّان — لا انقطاع حتى القرار.

## الأثر على الاختبار (Testing Impact)

الاختبار مستقل عن Compose — لا أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-011](../engineering/development-environment/local-services/lifecycle-specification.md).
