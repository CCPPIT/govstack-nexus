# ADR-1422: أداة اختبار البريد المحلي (Local Email Testing Tool)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1422 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§8.2 الثلاثة و**"Mailpit هو المرشح الأول للتقييم، وليس أداة معتمدة نهائياً"** و**"Decision: SHOULD — PENDING APPROVAL"** والحرفية الحاكمة: **"يجب ضمان عدم إرسال رسائل التطوير إلى عناوين حقيقية بالخطأ"** — **والقائم**: **لا تكوين بريد بالإعدادات** (فحص آلي: صفر EMAIL_ بconfig/settings) · لا Mailpit/MailHog بcompose (فحص آلي = 0) · IAM المعلن (لا بريد فعلي بلا حسابات) — و§24: Email Service Installation NOT AUTHORIZED.

## بيان المشكلة (Problem)

متى وأي أداة بريد اختبار تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (منع الإرسال الخارجي — Email Sent Externally High) · "Should" بالتصنيف · IAM المعلن (بلا مستخدمين بلا بريد) · §24 · معايير LS-019 التسعة.

## البدائل (Alternatives)

1. **تثبيت Mailpit الآن** — مرفوض: §24 حصراً + بلا بريد فعلي (IAM معلق) — الحاجة موثقة الغياب.
2. **تكوين SMTP حقيقي محلياً** — مرفوض: الحرفية الحاكمة — خطر الإرسال الخارجي.
3. **بلا توثيق** — مرفوض: القرار الجاهز يمنع عشوائية لاحقة.

## القرار المقترح (Proposed Decision)

استراتيجية **التدرج-الجاهز**: حتى أول بريد فعلي (بعد IAM) يكفي **Console Email Backend** القياسي (بلا خدمة — أأمن حرفياً) — وعند أول حاجة فحص غنية تقيَّم Mailpit أولاً (المرشح الحرفي) ثم MailHog بمعايير LS-019 — والاعتماد بقرار معتمد مع المتطلبات الستة §8.4 — التفصيل: [LS-006](../engineering/development-environment/local-services/email-testing-specification.md).

## العواقب (Consequences)

إيجابية: أأمن مسار موثق — الحرفية محترمة قبل وأثناء. سلبية: بلا واجهة فحص الآن — Console يكفي المرحلة.

## المخاطر (Risks)

Email Sent Externally (High — §23) — Console + القرار المؤجل يعالجان.

## الأثر الأمني (Security Impact)

بلا SMTP خارجي — صفر تسرب بريد بالتصميم الحالي.

## الأثر التشغيلي (Operational Impact)

بلا حاوية بريد — أخف — والخدمة جاهزة بقرار.

## الأثر على الاختبار (Testing Impact)

Email Capture معلقة (LS-017) — تُختبر بقرار اعتماد الأداة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-006](../engineering/development-environment/local-services/email-testing-specification.md).
