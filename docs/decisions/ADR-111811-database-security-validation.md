# ADR-111811: اعتماد تحقق أمن قواعد البيانات والبيانات (Database Security Validation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111811 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الفئات الحادية عشرية — **"يجب عدم استخدام بيانات حكومية حقيقية أو بيانات شخصية فعلية في الاختبارات دون تصريح وضوابط مناسبة"** — **والجسد الحي**: :memory: بالعزل الجذري والبيانات الاصطناعية السلفية (Seed/Factories — "هذا المثال تعليمي") وnexus-postgres بvolumes dev — والاتساق السلفي (منع نسخ بيانات المواطنين — §10.4 — D-111506).

## بيان المشكلة (Problem Statement)

هل تُعتمد منهجية تحقق موحدة للبيانات أم لكل قاعدة منهج؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (منع البيانات الحقيقية) · الفئات الحادية عشرية · الاتساق السلفي (Synthetic Data) · الجسد الحي (:memory:).

## البدائل (Options Considered)

1. **اختبار ببيانات حقيقية مجهولة** — مرفوض: الحرفية الحرفية تمنع بلا تصريح وضوابط.
2. **تحقق مخصص لكل مرحلة** — مرفوض: يفقد الاتساق مع الفئات الموحدة والتشفير والاحتفاظ.
3. **اعتماد المنهجية فوق الجسد الحي** — مقبول: :memory: والاصطناعية جاهزتان والفئات موحدة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد منهجية التحقق الحادية عشرية فوق الجسد الحي — والاختبار حصراً بالبيانات الاصطناعية والتعليمية — التفصيل: [../security-testing/database-security-test-specification.md](../security-testing/database-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: صفر بيانات حقيقية بالاختبارات — الحرفية محققة نمطاً. سلبية: بلا فحص فعلي للتشفير أو النسخ.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — قواعد الاختبار الحية كما هي (:memory:).

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/database-security-test-specification.md](../security-testing/database-security-test-specification.md).
