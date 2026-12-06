# ADR-111308: محاكاة الهوية (Identity Simulation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111308 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§11.1: **"محاكاة خدمة الهوية تسمح باختبار المصادقة والتفويض دون الاتصال بمزود هوية حقيقي"** — والسيناريوهات التسعة (§11.2) وقواعد الأمن الستة (§11.3): **"استخدام Test Signing Keys فقط" · "عدم استخدام مفاتيح Production" · "عدم نسخ Tokens حقيقية" · "عدم تسجيل Credentials في Logs" · "منع قبول Test Tokens في Production" · "الفصل بين Issuer وAudience وSigning Configuration حسب البيئة"** — والجسد: بلا تكامل هوية أصلاً (فحص آلي — §27).

## بيان المشكلة (Problem)

أي محاكاة هوية تُعتمد محصنة؟

## محددات القرار (Decision Drivers)

الأمن الستة (المفاتيح والTokens والفصل) · السيناريوهات التسعة · الحرفية الأمنية السلفية (الرفض من Backend — D-111209) · §27.

## البدائل (Options)

1. **مفاتيح Production بالاختبار** — مرفوض: القاعدتان 1/2 حرفياً.
2. **Test Tokens مقبولة في Production** — مرفوض: القاعدة 5 حرفياً — ثغرة قاتلة.
3. **بلا محاكاة هوية** — مرفوض: المصادقة والتفويض أعلى المخاطر — تحتاج اختباراً شاملاً (المصادقة السبعة سلفاً).

## القرار المقترح (Proposed Decision)

محاكاة **الهوية-الاختبارية-المحصنة**: Mock Identity بالسيناريوهات التسعة — والأمن الستة قيود مطلقة (Test Signing Keys حصراً · الفصل حسب البيئة · منع التسرب للإنتاج) — والبناء بقرار معتمد فوق عمارة الAdapters (لا تفاصيل Mock Server بالBusiness Logic — D-111306) — التفصيل: [D-111309](../engineering/development-environment/testing/integration/identity-simulation-specification.md).

## العواقب (Consequences)

إيجابية: اختبار أمني شامل بلا مخاطر مفاتيح. سلبية: بلا محاكاة — الفجوة بقرارها.

## المخاطر (Risks)

ثقة زائفة أمنية (نمط Missing Authorization Tests سلفاً) — الأمن الستة والسيناريوهات التسعة تعالجان.

## الأثر الأمني (Security Impact)

جوهر القرار — الأمن الستة قيود التصميم ذاتها.

## الأثر التشغيلي (Operational Impact)

الإعدادات حسب البيئة (D-111315) — لا قيم مشتركة.

## الأثر على الاختبار (Testing Impact)

المصادقة السبعة السلفية متسقة — المحاكاة تمد لا تبدل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111309](../engineering/development-environment/testing/integration/identity-simulation-specification.md).
