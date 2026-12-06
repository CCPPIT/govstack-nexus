# مواصفة جدولة المهام — Task Scheduling Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الجدولة (LS-005 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق استراتيجية الجدولة الدورية (§7) — **Decision: NOT REQUIRED UNTIL A SCHEDULING USE CASE IS APPROVED** (§7 حرفياً — القرار الحاسم الوحيد المعلن صراحة في المواصفة).

## النطاق

الأمثلة الخمسة §7.1 + التقنية المرشحة §7.2 + المتطلبات السبعة §7.3 — بجرد فعلي.

## التفاصيل التقنية

### 1) أمثلة الجدولة المحتملة الخمسة (§7.1)

تحديث بيانات الفهرس · مراجعة صلاحية السجلات · تقارير مجدولة · تنظيف بيانات مؤقتة · مزامنة معلومات المزودين — **لا واحدة منها منفذة** — صفر مهام دورية بالمستودع.

### 2) التقنية المرشحة والبدائل (§7.2)

Celery Beat المرشح عند اعتماد Celery — والبدائل الثلاثة القابلة للتقييم: Operating System Scheduler · Dedicated Scheduler · Application-Level Scheduling — والقائم: **schedules/ معلنة** بREADME الحرفي ("تعريف المهام الدورية (مثل تنظيف الجلسات وتقارير الصحة) عبر Celery Beat" + "سيتم تفعيل الجدولة الفعلية عند إدخال أول مهمة دورية في مرحلة لاحقة") — بلا beat_schedule بإعدادات Celery (فحص آلي).

### 3) متطلبات الجدولة السبعة (§7.3) — معلقة كاملة بقرار ADR-1421

Timezone Awareness (الأساس قائم: TIME_ZONE UTC + USE_TZ True — base.py) · Duplicate Execution Prevention · Failure Reporting · Execution History · Schedule Governance · Task Ownership · Monitoring — كلها تُصمم عند أول Use Case مجدول معتمد.

### 4) الحدود

لا beat ولا مهام دورية جديدة (§24: Worker Setup NOT AUTHORIZED) — المجلد المعلن يتجمد — لا بدائل تُفعَّل الآن.

## الاعتماديات

[worker-architecture.md](worker-architecture.md) · workers/schedules/README.md · قرار ADR-1421 · ADR-1376 (11.1.4 — Background Jobs السلف).

## معايير القبول

AC-05 (استراتيجية الجدولة مقيَّمة) — NOT REQUIRED حرفياً + المعلن القائم.

## المراجع

- [../backend/background-processing-assessment.md](../backend/background-processing-assessment.md) — BE-012 ("Periodic Tasks — Pending Assessment") · [local-services-readiness-report.md](local-services-readiness-report.md).
