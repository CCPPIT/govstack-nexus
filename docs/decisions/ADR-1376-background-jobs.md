# ADR-1376: المهام الخلفية (Background Jobs)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1376 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§14: **"لا يتم إدخال Celery وRedis إلى MVP إلا عند إثبات الحاجة"** حرفياً — **والقائم أغنى من "Candidate"**: celery[redis]>=5.4,<6 معلن + config/celery.py (app "govstack_nexus" · config_from_object CELERY_ · autodiscover_tasks) + workers/ (tasks/health_tasks.py @shared_task "workers.health.ping" · schedules/ · monitoring/) + EAGER بالاختبار — ولا مهمة أعمال فعلية بعد — و§21: Pending.

## بيان المشكلة (Problem)

أي استراتيجية مهام خلفية تُعتمد رسمياً بين الإعلان القائم والحرفية MVP؟

## محددات القرار (Decision Drivers)

الحرفية MVP صريحة · الإعلان القائم (من مراحل 10.x) · Unnecessary Background Workers (Medium — §24) · §25 (تشغيل Celery محظور).

## البدائل (Alternatives)

1. **إزالة Celery من pyproject** — مرفوض: §25 (لا تعديل اعتماديات) — والإعلان قائم من مراحل معتمدة.
2. **تشغيل workers/beat فعلياً الآن** — مرفوض: §25 حرفياً + بلا حاجة أعمال مثبتة.
3. **إضافة مهام أعمال استباقياً** — مرفوض: "لا تتم إضافة مكتبة لمجرد أنها شائعة" — والحاجة "قد تحتاج" (§14.1).

## القرار المقترح (Proposed Decision)

استراتيجية **الإعلان-المجمَّد مع الحاجة-القائدة**: الإعلان القائم (celery[redis] + config/celery.py + workers/) يظل كما هو بلا تشغيل — أول حاجة أعمال خلفية فعلية تفتح قرار اعتماد التشغيل الكامل — وPeriodic Tasks "Pending Assessment" حرفياً — التفصيل: [BE-012](../engineering/development-environment/backend/background-processing-assessment.md).

## العواقب (Consequences)

إيجابية: لا حمل تشغيلي بلا حاجة — البنية جاهزة عند الحاجة. سلبية: لا workers حية — الإعلان يظل غير مستثمر حتى القرار.

## المخاطر (Risks)

Unnecessary Background Workers (Medium — §24) — الحرفية MVP تعالج.

## الأثر الأمني (Security Impact)

بلا وسيط حي الآن — سطح أقل — التشغيل يمر بمراجعة أمنية بقراره.

## الأثر التشغيلي (Operational Impact)

docker-up يجهز Redis — والتشغيل الفعلي بقرار.

## الأثر على الاختبار (Testing Impact)

EAGER يجري المسار كاملاً بلا وسيط — health_tasks مجرى بالعزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-012](../engineering/development-environment/backend/background-processing-assessment.md).
