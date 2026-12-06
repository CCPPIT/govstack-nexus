# ADR-111207: إدارة بيانات الاختبار (Test Data Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111207 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§10.1 المبادئ السبعة (**Synthetic** · Deterministic · Reproducible · Isolated · Privacy-Safe · Easy to Reset · Representative) و§10.2 الفئات الثمانية و§10.3 الفصل الستي والحرفية: **"يجب تجنب Fixtures ضخمة تعتمد عليها اختبارات كثيرة بصورة تجعل فشل اختبار واحد يؤثر على اختبارات غير مرتبطة"** — والجسد الحي: **صفر ملفات Fixtures/Factories** (لا conftest — الاختبارات الحية self-contained) — وFactory Boy/Faker غير مثبتين — و§27: إنشاء Fixtures فعلية محظور.

## بيان المشكلة (Problem)

أي سياسة بيانات تُعتمد بلا Fixtures ضخمة؟

## محددات القرار (Decision Drivers)

المبادئ السبعة (Synthetic والخصوصية أولاً) · الحرفية (لا تأثير متبادل) · الجسد (self-contained حي) · §27.

## البدائل (Options)

1. **conftest ضخم شامل** — مرفوض: الحرفية صريحة ("فشل اختبار واحد يؤثر على اختبارات غير مرتبطة").
2. **بيانات حقيقية منقحة الآن** — مرفوض: §27 + "منع استخدام بيانات المواطنين الحقيقية إلا وفق سياسة معتمدة" (§4.2).
3. **بلا سياسة بيانات** — مرفوض: §10 صريح — والتوسع القادم (11.1.13) يحتاج الإطار.

## القرار المقترح (Proposed Decision)

سياسة **Synthetic-المعزول**: المبادئ السبعة معيار كل بيانات — والFactories (Factory Boy نمطاً) تُنشأ بقرار معتمد بعد البوابة — بمسؤولية محدودة لكل Factory (الفصل الستي — لا كنز مشترك) — والاختبارات الحية self-contained نمطاً معتمداً — والخصوصية قيد مطلق (Synthetic أو منقحة معتمدة — لا بيانات مواطنين) — التفصيل: [D-111207](../engineering/development-environment/testing/test-data-management-policy.md).

## العواقب (Consequences)

إيجابية: عزل مطلق — فشل واحد لا يعدي. سلبية: تكرار بسيط بالبناء — مقايضة مقصودة للعزل.

## المخاطر (Risks)

Unreliable Test Data (§26) — "Factories وSynthetic Data" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Privacy-Safe مبدأ — و"No secrets in repository" (§21) بلا استثناء.

## الأثر التشغيلي (Operational Impact)

Easy to Reset مبدأ — :memory: الحي نمطاً.

## الأثر على الاختبار (Testing Impact)

الثمانية الحية self-contained — الفئات الثمانية إطار التوسع.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111207](../engineering/development-environment/testing/test-data-management-policy.md).
