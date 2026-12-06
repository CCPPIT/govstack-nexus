# ADR-1430: استراتيجية فحوص الجاهزية (Health Check Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1430 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§16 (Service Health Status · Startup Errors) و§13.2 (Health Checks · Failure Detection) — **والقائم فعلاً**: healthcheck postgres (pg_isready — 5s/3s/10) وredis (ping — 5s/3s/10) + depends_on service_healthy (يمنع بدء backend/celery قبل الجاهزية) + /api/health/ بالتطبيق + test_observability (4 اختبارات) — **والفجوة**: backend وcelery وweb بلا healthcheck خاصة (فحص آلي = 2) — و§24: لا تعديل compose.

## بيان المشكلة (Problem)

أي استراتيجية فحوص جاهزية تُعتمد رسمياً وكيف تُغلق الفجوة؟

## محددات القرار (Decision Drivers)

القائم الحي (نمط الفحوص القياسي المثبت) · الفجوة الموثقة · §24 · مرجع 11.1.7 (Compose Strategy) · Service Health Status أول متطلب §16.

## البدائل (Alternatives)

1. **إضافة healthchecks للثلاثة الآن** — مرفوض: §24 (تعديل compose) — بقرار معتمد.
2. **إزالة الفحصين القائمين** — مرفوض: تدمير جاهزية مثبتة.
3. **فحوص خارجية يدوية** — مرفوض: يخالف التنسيق الآلي القائم.

## القرار المقترح (Proposed Decision)

استراتيجية **النمط-المعتمد**: فحوص compose القائمة (المعايير: أمر رسمي · interval 5s · timeout 3s · retries 10) نمط الاعتماد لكل خدمة — والامتداد للثلاثة المتبقية (backend: /api/health/ · celery: فحص ping · web: فحص HTTP) بقرار معتمد مع 11.1.7 — وتوسيع depends_on عندئذ — التفصيل: [LS-014](../engineering/development-environment/local-services/observability-specification.md).

## العواقب (Consequences)

إيجابية: نمط حي مثبت يعمم بقرار — الجاهزية محكومة. سلبية: الفجوة ×3 قائمة مؤقتاً — موثقة بقرارها ومرحلتها.

## المخاطر (Risks)

Complex Developer Setup (High) — الأتمتة القائمة تخفف.

## الأثر الأمني (Security Impact)

فحوص داخلية لا تكشف معلومات للخارج.

## الأثر التشغيلي (Operational Impact)

القاعدة وRedis مضمونتا الجاهزية آلياً — أساس التوسعة.

## الأثر على الاختبار (Testing Impact)

4 اختبارات observability حية — التطبيق مغطى.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-014](../engineering/development-environment/local-services/observability-specification.md).
