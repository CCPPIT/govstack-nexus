# ADR-1377: اشتراط Redis (Redis Requirement)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1377 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: Redis "Message Broker — Conditional Dependency" — **والقائم**: redis>=5.0,<7 معلن + redis:7-alpine بcompose (nexus_redisdata · ping healthcheck · "بدون سجل إلحاقي في التطوير") + CELERY_BROKER_URL (قاعدة 1) وCELERY_RESULT_BACKEND/REDIS_URL (قاعدة 0) وREDIS_URL [مطلوب] ب.env.example — و§21: Pending — و§25: إعداد Redis محظور.

## بيان المشكلة (Problem)

أي اشتراط لـRedis يُعتمد رسمياً (وسيط حصراً؟ كاش؟ كلاهما؟) والفرق بين قاعدتيه؟

## محددات القرار (Decision Drivers)

"Conditional Dependency" حرفياً · الفصل القائم (قاعدة 1 وسيط / قاعدة 0 نتائج-كاش) · §25 · حرفية MVP (ADR-1376).

## البدائل (Alternatives)

1. **Redis إلزامي لكل شيء الآن** — مرفوض: "لا يتم إدخال... إلا عند إثبات الحاجة" — والكاش بلا حاجة مثبتة.
2. **إزالة Redis** — مرفوض: §25 + الإعلان قائم مع Celery (المتطلب التقني للوسيط).
3. **قاعدة أخرى (Memcached)** — مرفوض: خارج المكدس المعلن §4.

## القرار المقترح (Proposed Decision)

الاشتراط القائم **شرطياً كما هو**: Redis وسيطاً حصراً عند تفعيل Celery (قاعدة 1) ومخزن نتائج (قاعدة 0) — الكاش العام مستقبلي بقرار عند أول حاجة — وفصل القاعدتين معياراً لا يُختر — التفصيل: [BE-012](../engineering/development-environment/backend/background-processing-assessment.md).

## العواقب (Consequences)

إيجابية: الاشتراط الشرطي حرفي — لا حمل كاش بلا حاجة. سلبية: الكاش معلق — Redis غير مستثمر حتى تفعيل الوسيط.

## المخاطر (Risks)

Unnecessary Background Workers (Medium) — الشرطية تعالج.

## الأثر الأمني (Security Impact)

بلا أمر إلحاقي بالتطوير (حرفي compose) — والتشغيل الإنتاجي بقراره الأمني.

## الأثر التشغيلي (Operational Impact)

REDIS_URL/CELERY_BROKER_URL [مطلوب] — التشغيل موحد.

## الأثر على الاختبار (Testing Impact)

EAGER يتجاوز Redis كلياً بالاختبار — عزل مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-012](../engineering/development-environment/backend/background-processing-assessment.md).
