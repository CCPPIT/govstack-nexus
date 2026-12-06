# ADR-111317: الانتقال من Mock إلى Sandbox (Mock-to-Sandbox Transition)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111317 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§8.2 المبدأ المعماري: **"يجب أن يتعامل Backend مع Interfaces وAdapters، وليس مع تفاصيل Mock Server مباشرة"** — والحرفية الحاكمة: **"يجب أن يكون الانتقال بين Mock وSandbox وProduction Configuration-controlled، وليس مبنياً على تغييرات يدوية داخل Business Logic"** — وقواعد §18.2 (**"منع استخدام Mock Endpoints في Production"**) — والجسد: Adapter Pattern معلن معمارية المنصة + adapters ×4 بالجرد بلا تنفيذ — و§27.

## بيان المشكلة (Problem)

كيف ينتقل النظام بين Mock وSandbox والإنتاج بلا تعديل يدوي؟

## محددات القرار (Decision Drivers)

الحرفيتان (Interfaces/Adapters حصراً · الانتقال بالإعدادات) · قاعدة §18.2 (منع Mock بالإنتاج) · سلاسل CFG (فصل البيئات والأسرار) · §27.

## البدائل (Options)

1. **تعديل يدوي بالBusiness Logic** — مرفوض: الحرفية صريحة ("وليس مبنياً على تغييرات يدوية داخل Business Logic").
2. **Mock Endpoints في Production** — مرفوض: §18.2 حرفياً ("منع استخدام Mock Endpoints في Production") — ثغرة قاتلة.
3. **اقتران مباشر بتفاصيل Mock Server** — مرفوض: المبدأ المعماري صريح ("Interfaces وAdapters").

## القرار المقترح (Proposed Decision)

انتقال **Configuration-controlled-بالأدوار**: Backend يتعامل مع Interfaces وAdapters حصراً — والمستوى (Mock/Sandbox/Production) قيمة إعدادات معتمدة بكل بيئة (نمط DJANGO_SETTINGS_MODULE الصريح الحي) — وقاعدة المنع المطلقة (Mock لا يصل الإنتاج أبداً) — والتحقق من Environment قبل التشغيل (القاعدة 3) — ورفض الإعدادات غير المتوافقة (القاعدة 6) — والاتصال الحقيقي (Sandbox فأعلى) بقرارات مستقلة معتمدة — التفصيل: [D-111306](../engineering/development-environment/testing/integration/mock-services-architecture.md).

## العواقب (Consequences)

إيجابية: الانتقال بلا تعديل كود — البيئات محصنة. سلبية: بلا تكاملات فعلية — القرار إطارها المستقبلي.

## المخاطر (Risks)

Environment Drift وثقة زائفة (§26) — التحقق من البيئة والرفض الصارم يعالجان.

## الأثر الأمني (Security Impact)

جوهر القرار — منع Mock بالإنتاج والفصل حسب البيئة.

## الأثر التشغيلي (Operational Impact)

الإعدادات الخمسة settings الحية نمطاً — لا قيم افتراضية خطرة.

## الأثر على الاختبار (Testing Impact)

الاختبارات بMock حصراً — الإنتاج بلا مسار Mock إطلاقاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111306](../engineering/development-environment/testing/integration/mock-services-architecture.md).
