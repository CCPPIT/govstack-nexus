# ADR-111517: التحقق بعد النشر (Post-Deployment Verification)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111517 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§19.1 الحرفية الحاكمة: **"نجاح Deployment لا يعني بالضرورة أن التطبيق يعمل بصورة صحيحة"** — والفئات التسع (§19.2) وSmoke الخمسة (§19.3) والحرفيات: **"يجب استخدام حسابات وبيانات اختبار مخصصة، وعدم استخدام بيانات مستخدمين حقيقيين في Smoke Tests"** — **والجسد الحي نمطاً**: Health Endpoint منفذ فعلاً (سلف الملاحظة — test_observability حي) — و§28 (لا نشر الآن).

## بيان المشكلة (Problem)

أي تحقق بعد النشر يُعتمد بلا بيانات حقيقية؟

## محددات القرار (Decision Drivers)

الحرفية (النجاح لا يعني الصحة) · التسعة · الـSmoke الخمسة وحرفيتا البيانات · قاعدة Test Accounts السلفية · §28.

## البدائل (Options)

1. **الاكتفاء بنجاح النشر** — مرفوض: الحرفية صريحة ("لا يعني بالضرورة أن التطبيق يعمل").
2. **Smoke ببيانات حقيقية** — مرفوض: الحرفية صريحة ("عدم استخدام بيانات مستخدمين حقيقيين").
3. **بلا تحقق** — مرفوض: CD-012 هدف معلن — و"Deployment Without Monitoring" (§27).

## القرار المقترح (Proposed Decision)

تحقق **بعد-النشر-المسند**: الفئات التسع إطار قبول كل نشر (Health الحي نمطاً) — وSmoke الخمسة بحسابات وبيانات مخصصة حصراً — والارتباط بإشارات الإصدار (D-111516) — والجدول إجباري لكل Stage 3+ (§30) — التفصيل: [D-111515](../engineering/development-environment/cicd/post-deployment-verification.md).

## العواقب (Consequences)

إيجابية: النشر مسند بالفحوص لا بالافتراض. سلبية: بلا نشر — الإطار مستقبلي جاهز.

## المخاطر (Risks)

Deployment Without Monitoring (§27) — "Post-Deployment Observability" تعالج حرفياً.

## الأثر الأمني (Security Impact)

فئة Security (مؤشرات الفشل الأمني) وAuthorization بالجدول — بلا تخطي.

## الأثر التشغيلي (Operational Impact)

Health Endpoint الحي نمط الـSmoke — البقية بعد أول نشر.

## الأثر على الاختبار (Testing Impact)

Test Accounts مخصصة نمطاً — لا بيانات مواطنين أبداً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111515](../engineering/development-environment/cicd/post-deployment-verification.md).
