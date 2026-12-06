# ADR-1421: استراتيجية جدولة المهام (Task Scheduling Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1421 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§7 الحرفية الحاكمة: **"Decision: NOT REQUIRED UNTIL A SCHEDULING USE CASE IS APPROVED"** — والقائم: schedules/ معلنة بREADME الحرفي ("سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية في مرحلة لاحقة") + Celery Beat مرشح عند اعتماد Celery + بدائل ثلاثة (OS Scheduler · Dedicated · App-Level) — **بلا beat_schedule** (فحص آلي) — و§24.

## بيان المشكلة (Problem)

متى وكيف تُعتمد الجدولة الدورية؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (بلا Use Case معتمد لا جدولة) · المتطلبات السبعة §7.3 · §24 · المجلد المعلن الحرفي.

## البدائل (Alternatives)

1. **تفعيل Celery Beat بجدول تجريبي** — مرفوض: الحرفية صريحة (بلا Use Case معتمد) + §24.
2. **OS Scheduler (cron/Task Scheduler) الآن** — مرفوض: يعدل خدمات Windows (§24/§19) وبلا حاجة.
3. **بلا توثيق نهائياً** — مرفوض: التوثيق ضروري للقرار الجاهز.

## القرار المقترح (Proposed Decision)

الجدولة **NOT REQUIRED** حتى أول Use Case مجدول معتمد (حرفياً) — وعندئذ تُقيَّم الأربعة (Beat · OS · Dedicated · App-Level) بمعايير المراجعة الموحدة ([LS-019](../engineering/development-environment/local-services/compatibility-review.md)) — والمتطلبات السبعة تصمم مع القرار — والمجلد المعلن يتجمد — التفصيل: [LS-005](../engineering/development-environment/local-services/scheduling-specification.md).

## العواقب (Consequences)

إيجابية: القرار الأوضح حرفياً — صفر حمل جدولة. سلبية: بلا دورية الآن — الموثق بالحرفية.

## المخاطر (Risks)

Unnecessary Services (High) — NOT REQUIRED تعالج جذرياً.

## الأثر الأمني (Security Impact)

بلا مهام دورية — بلا نوافذ تنفيذ غير مراقبة.

## الأثر التشغيلي (Operational Impact)

بلا beat process — تشغيل أخف.

## الأثر على الاختبار (Testing Impact)

بلا اختبارات جدولة — تتاح بقرارها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-005](../engineering/development-environment/local-services/scheduling-specification.md).
