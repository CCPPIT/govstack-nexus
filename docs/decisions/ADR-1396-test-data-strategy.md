# ADR-1396: استراتيجية بيانات الاختبار (Test Data Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1396 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§16.3 الخمسة (Synthetic · Non-Sensitive · Reproducible · Isolated · Documented) — **والقائم فعلاً**: كائنات اختبار برمجية داخل الاختبارات الخمسة + MD5PasswordHasher ("للاختبارات فقط وليس الإنتاج" — تعليق حرفي) + :memory: العابرة تضمن العزل والتكرار — وFactory Boy مرشحة غير مثبتة — و§25.

## بيان المشكلة (Problem)

أي استراتيجية بيانات اختبار تُعتمد رسمياً ومتى تتوسع؟

## محددات القرار (Decision Drivers)

الخمسة حرفياً · القائم الحي · §25 (لا تثبيت Factory Boy) · Compatibility Review (§16.2 — BE-014/BE-019) · بيانات حكومية حساسة مستقبلاً.

## البدائل (Alternatives)

1. **تثبيت Factory Boy الآن** — مرفوض: §25 + المراجعة المعلقة — بقرار عند أول توسعة بيانات.
2. **بيانات JSON ثابتة مشتركة** — مرفوض جزئياً: أقل مرونة — تقييم مع Factory Boy بالقرار نفسه.
3. **بيانات إنتاج منزلة** — مرفوض: Production Data in Development **Critical** — الحرفية §7 صريحة.

## القرار المقترح (Proposed Decision)

استراتيجية **الكود-القائد**: بيانات الاختبار تُبنى برمجياً داخل الاختبارات (القائم) بالخمسة معياراً — وFactory Boy (أو بديلها) تقيَّم ببوابة Compatibility Review وتُعتمد بقرار عند أول توسعة تحتاج مولدات — وحظر بيانات الإنتاج قيد مطلق — التفصيل: [DBE-014](../engineering/development-environment/database/testing-specification.md).

## العواقب (Consequences)

إيجابية: الخمسة مغطاة فعلاً بلا أدوات — تكلفة صفرية. سلبية: التوسع اليدوي مكلف عند كثرة النماذج — القرار جاهز.

## المخاطر (Risks)

Production Data in Development (**Critical**) — الحظر المطلق يعالج.

## الأثر الأمني (Security Impact)

Non-Sensitive حرفياً — لا بيانات حقيقية بالاختبار أبداً.

## الأثر التشغيلي (Operational Impact)

اختبارات ذاتية التوليد — لا ملفات بيانات للصيانة.

## الأثر على الاختبار (Testing Impact)

22 اختباراً حية بنمط البيانات البرمجي — شاهد النمط.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-014](../engineering/development-environment/database/testing-specification.md).
