# ADR-111310: محاكاة الرسائل (Messaging Simulation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111310 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§13.1 السيناريوهات التسعة (Accepted · Delivered · Delayed · Failed · Invalid Recipient · Provider Unavailable · Rate Limit · Duplicate · Webhook Delivery) — والخيارات الثلاثة (Mailpit · MailHog · Django Console Email Backend) والحرفية: **"يمكن استخدام هذه الخيارات حسب الحاجة، بعد مراجعة توافقها مع البيئة المحلية"** — والحرفية الحاكمة: **"يجب ألا ترسل الاختبارات رسائل حقيقية إلى مستلمين خارجيين"** — والجسد: EAGER الحي (المهام فورية بلا وسيط) — و§27: تثبيت Mailpit/MinIO محظور.

## بيان المشكلة (Problem)

أي محاكاة رسائل تُعتمد بلا تسرب خارجي؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (لا رسائل حقيقية) · الخيارات الثلاثة (بمراجعة التوافق) · الجسد (EAGER نمط العزل) · §27.

## البدائل (Options)

1. **SMTP حقيقي بالاختبارات** — مرفوض: الحرفية صريحة ("يجب ألا ترسل الاختبارات رسائل حقيقية").
2. **خادم بريد فوري بلا مراجعة** — مرفوض: "بعد مراجعة توافقها مع البيئة المحلية" — والقرار أداة-أداة.
3. **بلا اختبار رسائل** — مرفوض: الإشعارات جزء التكاملات (INT-006) — والالتزامات تحتاج تحققاً.

## القرار المقترح (Proposed Decision)

محاكاة **الرسائل-المحلية-حصراً**: Mock Messaging بالتسعة — والبريد المحلي بخيار واحد معتمد بقرار (من الثلاثة بعد مراجعة التوافق — Django Console نمطاً الأبسط للاختبارات) — وEAGER الحي يضمن الفورية بلا وسيط — ولا مستلمين خارجيين أبداً — والبناء بقرار معتمد — التفصيل: [D-111311](../engineering/development-environment/testing/integration/messaging-simulation-specification.md).

## العواقب (Consequences)

إيجابية: صفر تسرب خارجي — الإشعارات تختبر محلياً. سلبية: بلا بنية بريد — الفجوة بقرارها.

## المخاطر (Risks)

إزعاج خارجي غير مقصود (نمط Unsafe Simulation) — الحرفية الحاكمة تعالج.

## الأثر الأمني (Security Impact)

Invalid Recipient اختبار — والسجلات بلا بيانات مستلمين حساسة (§21.2).

## الأثر التشغيلي (Operational Impact)

EAGER القائم كما هو — خيار البريد بقرار.

## الأثر على الاختبار (Testing Impact)

INT-006 مدخل التحقق — التسعة إطار القبول.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111311](../engineering/development-environment/testing/integration/messaging-simulation-specification.md).
