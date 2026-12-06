# تقييم المعالجة الخلفية — Background Processing Assessment

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم المعالجة الخلفية (BE-012 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تقييم حاجة المعالجة خارج HTTP Request Lifecycle (§14) — دون تشغيل Celery أو إعداد Redis (§25) — مع **"لا يتم إدخال Celery وRedis إلى MVP إلا عند إثبات الحاجة"** (حرفياً).

## النطاق

الأمثلة الخمسة §14.1 + المعمارية §14.2 + تقييم التقنيات §14.3 — بجرد فعلي يكشف وضعاً أغنى من "مقترح".

## التفاصيل التقنية

### 1) الحالات المستقبلية الخمسة (§14.1)

Notifications · Large File Processing · Compliance Processing · Integration Synchronization · Long-Running Jobs — كلها "قد تحتاج" — لا واحدة منها منفذة فعلياً بمنطق أعمال.

### 2) المعمارية (§14.2) — القائم يطابق التدفق حرفياً

Django Application → Task Submission (workers/tasks) → Message Broker (Redis قاعدة 1 — CELERY_BROKER_URL) → Background Worker (config/celery.py: app "govstack_nexus" + autodiscover_tasks) → Task Execution (EAGER بالاختبار) → Result/Status (CELERY_RESULT_BACKEND — Redis قاعدة 0).

### 3) تقييم التقنيات الأربعة (§14.3) — الوضع الفعلي

| Technology | Purpose | Status §14.3 | الوضع الفعلي (جرد) |
|---|---|---|---|
| Celery | Distributed Task Queue | Candidate | **معلن**: celery[redis]>=5.4,<6 + config/celery.py + workers/tasks/health_tasks.py (@shared_task "workers.health.ping") — قرار ADR-1376 Pending |
| Redis | Broker / Cache | Candidate | **معلن**: redis>=5.0,<7 + redis:7-alpine بcompose (nexus_redisdata + ping healthcheck) — قرار ADR-1377 Pending |
| Django Management Commands | Operational Tasks | Proposed | قائمة بالوحدات (manage.py) |
| Scheduled Jobs | Periodic Tasks | Pending Assessment | لا beat schedule قائم — موثق معلق |

### 4) وضع الاختبار — العزل الحرفي

CELERY_TASK_ALWAYS_EAGER=True بtesting.py: "تنفيذ مهام Celery فورياً في نفس العملية (بدون وسيط) أثناء الاختبارات" — وbase.py الافتراضي False (تنفيذ فعلي عبر الوسيط) — عزل الاختبار عن البنية التحتية مثبت.

### 5) القرار

الإعلان القائم (من مراحل 10.x) يظل **Conditional Dependency** (§4 حرفياً) — الاعتماد الكامل التشغيلي (وسيط حي + جدولة + مراقبة workers) قرار مستقبلي معتمد (ADR-1376/1377) — تخفيف خطر Unnecessary Background Workers (Medium) بالحرفية أعلاه.

## الاعتماديات

[database-connectivity-specification.md](database-connectivity-specification.md) · [logging-specification.md](logging-specification.md) · قراري ADR-1376/1377.

## معايير القبول

AC-13 (حاجة المعالجة الخلفية مقيَّمة) — الأربعة بالحالة الفعلية + حرفية MVP.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) — خدمات التطوير · [backend-environment-architecture.md](backend-environment-architecture.md).
