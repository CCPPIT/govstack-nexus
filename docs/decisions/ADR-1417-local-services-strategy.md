# ADR-1417: استراتيجية الخدمات المحلية (Local Services Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1417 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§2 المبدأ الحاكم: **"لا نضيف أي Local Service إلا إذا كانت هناك حاجة وظيفية أو هندسية واضحة تبرر وجودها"** + تصنيف §4.2 التسعي (Must · Conditional · Should · Could) — **والقائم**: الخمس الحاويات بcompose (postgres · redis · backend · celery-worker · web) من مراحل معتمدة + صفر خدمات Email/Mock/Webhook/Monitoring (فحص آلي) + READMEs معلنة (cache · monitoring · security · storage · schedules) — و§24: لا تثبيت ولا إنشاء.

## بيان المشكلة (Problem)

أي استراتيجية خدمات محلية تُعتمد رسمياً وكيف تُحكم الحاجة؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (الحاجة تسبق الخدمة) · التصنيف التسعي حرفياً · §24 · التوصية "البدء بتقييم Profile A" (§19) · الجسد القائم المعلن.

## البدائل (Alternatives)

1. **تشغيل كل الخدمات التسع** — مرفوض: يخالف الحرفية والتوصية وExcessive Consumption.
2. **إيقاف الخدمات المعلنة (redis/celery)** — مرفوض: §24 (لا تعديل compose) + إعلان معتمد سابقاً.
3. **بلا استراتيجية** — مرفوض: الحرفية إلزامية — التصنيف هو الإطار.

## القرار المقترح (Proposed Decision)

استراتيجية **التصنيف-الحاكم**: كل خدمة تتبع أولويتها الحرفية (Must · Conditional · Should · Could) — والاعتماد بالحاجة الموثقة حصراً — والإعلانات القائمة (الخمس) تتجمد كما هي بلا استثمار تشغيلي جديد حتى قراراتها — والملامح الثلاثة (§19) مقياس التوسعة — التفصيل: [LS-001](../engineering/development-environment/local-services/local-services-architecture.md) و[LS-002](../engineering/development-environment/local-services/service-inventory.md).

## العواقب (Consequences)

إيجابية: إطار حكم موحد يمنع تضخم البيئة (Unnecessary Services High معالج). سلبية: الإعلانات القائمة تبقى غير مستثمرة حتى قرارات الحاجة.

## المخاطر (Risks)

Unnecessary Services (High — §23) — الحرفية والتصنيف يعالجان.

## الأثر الأمني (Security Impact)

كل خدمة أقل = سطح أقل — "لا اعتبار الأمن من المحلي" (§15 حرفياً).

## الأثر التشغيلي (Operational Impact)

بيئة خفيفة قابلة للتوسع بقرار — Lightweight حرفياً بالاختبار.

## الأثر على الاختبار (Testing Impact)

22 اختباراً بلا أي خدمة مساندة — العزل مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-001](../engineering/development-environment/local-services/local-services-architecture.md).
