# ADR-111302: توليد البيانات الاصطناعية (Synthetic Data Generation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111302 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§4.1 الحرفية: **"دون أن تكشف بيانات حقيقية أو تعتمد على معلومات حساسة"** — والمتطلبات السبعة (Validity · Consistency · Uniqueness · Reproducibility · Diversity · Privacy · Traceability) — و§4.4 الحرفية: **"هذا المثال تعليمي، ولا يمثل مولداً تم إنشاؤه أو اعتماده للمشروع"** — والجسد: Faker غير مثبت (فحص آلي — §27: التوليد محظور).

## بيان المشكلة (Problem)

أي استراتيجية توليد تُعتمد بلا بيانات حقيقية؟

## محددات القرار (Decision Drivers)

السبعة (الخصوصية والحتمية أولاً) · Seed ثابت مفضل ("يفضل دعم Seed ثابت لتوليد نتائج قابلة للتكرار") · الجسد (صفر مولد) · §27.

## البدائل (Options)

1. **مولد عشوائي غير حتمي** — مرفوض: Reproducibility مطلب صريح — فشل غير قابل للتكرار.
2. **بيانات حقيقية منقحة** — مرفوض: الحرفية صريحة + §27 (بيانات المواطنين محظورة).
3. **بلا توليد للأبد** — مرفوض: التوسع (Factories/Seed) يحتاج مولداً منضبطاً.

## القرار المقترح (Proposed Decision)

استراتيجية **Synthetic-الحتمي-المنضبط**: المبادئ السبعة معيار كل توليد — وSeed ثابت (نمط Faker.seed التعليمي) للتكرارية — والمجالات الاثنا عشر موأمة مع كيانات المستودع عند الاعتماد — والمولد (Faker نمطاً) بقرار معتمد بعد البوابة — والخصوصية قيد مطلق — التفصيل: [D-111302](../engineering/development-environment/testing/integration/synthetic-data-specification.md).

## العواقب (Consequences)

إيجابية: تكرارية وآمنة — سيناريوهات قابلة لإعادة الإنتاج. سلبية: بلا مولد الآن — التأجيل مقصود ب§27.

## المخاطر (Risks)

Unrealistic Synthetic Data (§26) — Validity/Diversity والسيناريوهات تعالج.

## الأثر الأمني (Security Impact)

Privacy وTraceability — مصدر كل مجموعة معروف.

## الأثر التشغيلي (Operational Impact)

:memory: الحي نمطاً — المولد بقرار.

## الأثر على الاختبار (Testing Impact)

القيم المضمنة يدوياً بالحي — المولد يوسع لا يبدل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111302](../engineering/development-environment/testing/integration/synthetic-data-specification.md).
