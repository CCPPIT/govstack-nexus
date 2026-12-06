# ADR-11112: استراتيجية عزل البيئات (Environment Isolation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11112 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§12: أربع بيئات (Local Development · Automated Testing · Staging · Production) لكل منها الاحتياجات الست — والفعلي: settings مفصولة (development/testing/production + staging.py غائبة تصميمياً) وplaceholders هيكلية (infrastructure/environments/development|staging|production بREADME + .env.example) وproduction.py يرفض الإقلاع الناقص.

## بيان المشكلة (Problem)

كيف تُفصل البيئات كلياً (إعدادات · اعتماديات · وصول) دون تهيئة فعلية لبيئة بعيدة في هذه المرحلة؟

## محددات القرار (Decision Drivers)

Environment Isolation (§2) · الاحتياجات الست (§12 حرفياً) · عرف staging.py (تنشأ عند الحاجة المعتمدة) · §14 (Environment Separation) · §21.

## البدائل (Alternatives)

1. **settings وحيد بمتغيرات بيئة فقط** — مرفوض: عزل أضعف وفقدان الفروق البنيوية بين البيئات.
2. **إنشاء staging.py الآن** — مرفوض: بلا بيئة staging فعلية — قرار حاجز معتمد (عرف 10.x/11).
3. **تهيئة بيئة سحابية للتحقق** — مرفوض: §21 و§14 المرحلة 11 (لا حسابات سحابية).

## القرار المقترح (Proposed Decision)

عزل بثلاث آليات قائمة: (1) ملفات settings منفصلة لكل بيئة برفض-إقلاع الإنتاج، (2) placeholders هيكلية بأدلة البيئات الثلاث ب.env.example موضعية، (3) اعتماديات اختبار معزولة (SQLite · EAGER · MD5) — وبيئة staging الفعلية تبنى عند أول حاجة إصدار معتمدة — التفصيل: [DEA-009](../engineering/development-environment/environment-isolation-model.md).

## العواقب (Consequences)

إيجابية: عزل مثبت الفعلي بالاختبارات ورفض صريح للإنتاج الناقص. سلبية: placeholders بلا وظيفة تشغيلية حالياً — موثقة كخريطة.

## المخاطر (Risks)

خلط متغيرات بيئات — القوالب المنفصلة والمحقق (لا .env ملتزم) يحدان.

## الأثر الأمني (Security Impact)

اعتماديات مستقلة لكل بيئة (Independent Credentials) — لا أسرار مشتركة ولا ملتزمة.

## الأثر التشغيلي (Operational Impact)

مسار إصدار مستقبلي (staging→production) له بنية جاهزة بلا إعادة تصميم.

## الأثر على الاختبار (Testing Impact)

الاختبارات بيئة ذاتية كلياً — صفر تأثير من إعدادات الأجهزة المحلية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-009](../engineering/development-environment/environment-isolation-model.md).
