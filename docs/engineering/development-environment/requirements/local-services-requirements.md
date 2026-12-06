# متطلبات الخدمات المحلية (Local Services Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات الخدمات المحلية |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

**"تحديد الحد الأدنى من الخدمات اللازمة لتشغيل النظام"** (§10 حرفياً) — **"لا تتم إضافة Redis أو Celery أو Search Engine تلقائياً"** (حرفياً).

## النطاق

جدول الخدمات الست بحالته الفعلية — بلا خدمة جديدة (§26 حرفياً).

## التفاصيل التقنية

### جدول الخدمات (§10 حرفياً — بالأدلة الفعلية)

| الخدمة | المتطلب | الحالة | الدليل الفعلي |
|---|---|---|---|
| PostgreSQL | Relational Persistence | **Proposed** | حاوية compose قائمة (16-alpine · nexus_pgdata · healthcheck) |
| Redis | Cache / Message Broker | **Optional** | حاوية قائمة — بلا استهلاك إلزامي (Could Have §21) |
| Celery | Background Processing | **Conditional** | اعتمادية بلا خدمة compose دائمة — TASK_ALWAYS_EAGER بالاختبار — **عند الحاجة** (Could Have §21) |
| Object Storage | File Management | **Future Assessment** | placeholder هيكلي (infrastructure/storage) — غائبة |
| Search Engine | Advanced Search | **Future Assessment** | غائبة — pg_trgm تهيئي فقط |
| Email Testing | Notification Testing | **Future Assessment** | غائبة |

### قاعدة الحد الأدنى

الخدمة القائمة تبقى كما هي بلا تعديل، وكل خدمة جديدة تمر بالحرفية §10 والقاعدة §3 (المرحلة 11: Redis/Celery فقط بحاجة تشغيلية مثبتة) — **"يجب عدم تشغيل خدمات غير مطلوبة لمجرد أنها شائعة في المشاريع الكبيرة"** (حرفياً — عرف DEA-006).

## الاعتماديات

[معمارية الخدمات المحلية DEA-006](../local-services-architecture.md) · [ADR-11110 اعتماديات الخدمات](../../../decisions/ADR-11110-local-service-dependencies.md) · [DERA-009 الحاويات](containerization-requirements.md).

## معايير القبول

- **AC-08**: تحديد Local Services Requirements — الجدول الستي أعلاه بحالته الفعلية.
- صفر خدمة جديدة مشغلة أو معرفة (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md) (Redis/Celery بالنسخة الأولى).
