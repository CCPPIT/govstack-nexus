# ADR-1427: إدارة دورة حياة الخدمات (Service Lifecycle Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1427 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§13.1 الدورة السباعية و§13.2 الثمانية — **والقائم**: docker-up/down (Makefile بcompose -f المسار الصريح) + healthchecks آلية + depends_on service_healthy + restart unless-stopped ×5 + volumes مسماة + سجلات JSON — والفجوة: backend/celery/web بلا healthcheck (فحص آلي = 2 فقط) — و§24: لا سكربتات جديدة.

## بيان المشكلة (Problem)

أي نموذج دورة حياة يُعتمد رسمياً وكيف تُغلق الفجوات؟

## محددات القرار (Decision Drivers)

الدورة والمتطلبات حرفياً · القائم الحي · §24 · Complex Developer Setup (High) — Simplified Workflow معالجه · 11.1.7 (المرجع الحرفي للcompose).

## البدائل (Alternatives)

1. **سكربتات lifecycle جديدة (start-all.ps1)** — مرفوض: §24 + الأوامر القائمة تكفي (بساطة حرفياً).
2. **healthchecks للجميع الآن** — مرفوض: تعديل compose §24 — بقرار ADR-1430/11.1.7.
3. **تشغيل يدوي لكل حاوية** — مرفوض: يكسر التنسيق والجاهزية.

## القرار المقترح (Proposed Decision)

نموذج **الدورة السباعية بالأوامر القائمة**: up → healthcheck آلي → develop → down → تحقق volumes — المتطلبات الثمانية معياراً — الفجوة الموثقة (healthchecks ×3 المتبقية) تُغلق بقرار ADR-1430 مع 11.1.7 — لا سكربتات جديدة — التفصيل: [LS-011](../engineering/development-environment/local-services/lifecycle-specification.md).

## العواقب (Consequences)

إيجابية: نموذج بسيط حي موحد (أمران) — Complex Developer Setup معالج. سلبية: 3 من 5 خدمات بلا healthcheck — فجوة موثقة بقرارها.

## المخاطر (Risks)

Complex Developer Setup (High — §23) — Simplified Workflow (الأمران) يعالج.

## الأثر الأمني (Security Impact)

بلا سكربتات صلاحيات عالية — أوامر compose القياسية.

## الأثر التشغيلي (Operational Impact)

أمرا up/down موحدان عبر Makefile ومكافئات PowerShell.

## الأثر على الاختبار (Testing Impact)

الاختبار مستقل عن الدورة كلياً (:memory:) — لا تداخل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-011](../engineering/development-environment/local-services/lifecycle-specification.md).
