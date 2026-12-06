# ADR-1418: اشتراط Redis (Redis Requirement)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1418 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Conditional** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§5.4 معايير الاعتماد الأربعة و**"لا يتم إضافة Redis لمجرد أن المنصة تستخدم Django"** و**"Decision: CONDITIONAL — PENDING APPROVAL"** حرفياً — **والقائم**: redis:7-alpine بcompose (وسيط بقاعدة 1 + عام بقاعدة 0) + REDIS_URL/CELERY_BROKER_URL [مطلوب] + **صفر استخدام Redis داخل modules** (فحص آلي) — والسلف: ADR-1377 (11.1.4 — Redis Requirement Pending) — و§24: Redis Installation NOT AUTHORIZED.

## بيان المشكلة (Problem)

هل ثبتت حاجة Redis رسمياً وبأي نطاق؟

## محددات القرار (Decision Drivers)

المعايير الأربعة حرفياً (Distributed Caching · Celery Broker · Shared Temporary State · High-Frequency Cache Ops) · الفعلي: الوسيط وحده مفعّل · §24 · الحرفية الحاكمة للمرحلة.

## البدائل (Alternatives)

1. **اعتماد Redis شاملاً (كاش + وسيط)** — مرفوض مؤقتاً: بلا استخدام كاش بالكود — المعيار 1 غير محقق.
2. **إزالة Redis من compose** — مرفوض: §24 + الوسيط مطلوب تقنياً للخادم المعلن.
3. **بلا قرار** — مرفوض: الحالة Conditional حرفية — القرار يوثق الشروط.

## القرار المقترح (Proposed Decision)

اشتراط Redis **شرطي بالوسيط حصراً**: المعيار المحقق الوحيد هو Celery Broker (2/4) — والكاش والمؤقت المشترك والمعدل العالي غير محققة (بلا كود) — الاعتماد الكامل (كاش · أوراق اعتماد · حدود ذاكرة) بقرار عند أول حاجة موثقة — والحالة تبقى Conditional حتى البوابة — التفصيل: [LS-003](../engineering/development-environment/local-services/redis-architecture.md).

## العواقب (Consequences)

إيجابية: القرار مؤسس بالمعايير لا بالتقليد — "لمجرد Django" مرفوض حرفياً. سلبية: نصف قيمة Redis غير مستثمرة — الكاش معلق بقراره.

## المخاطر (Risks)

Redis Misconfiguration (High — §23) — مراجعة الأمن (LS-013) تعالج قبل أي توسعة.

## الأثر الأمني (Security Impact)

بلا auth حالياً (محلي موثق) — أي توسعة بقرارها الأمني — الربط المحلي الحصري بقرار ADR-1429.

## الأثر التشغيلي (Operational Impact)

الحاوية القائمة تعمل كما هي — بلا limits ذاكرة (موثق بLS-015).

## الأثر على الاختبار (Testing Impact)

EAGER يتجاوز Redis كلياً — عزل مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-003](../engineering/development-environment/local-services/redis-architecture.md).
