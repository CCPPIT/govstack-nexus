# مواصفة تصميم المعالجة الخلفية (Background Processing Design)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تصميم المعالجة الخلفية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-12 |
| **الخرج المرتبط** | BE-012 — Background Processing Design |
| **الإصدار / الحالة** | 1.0 — Proposed (الأساس منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق تجهيز المعالجة غير المتزامنة وفق §13 — **دون بناء أي Business Tasks** (نطاق صريح).

## النطاق

- **يشمل:** Celery/Redis المعتمدان، قواعد المهام، إعادة المحاولة والوصولية والمراقبة.
- **لا يشمل:** تنفيذ مهام الإشعارات/التقييم/التوثيق (أمثلة §13 مستقبلية).

## التفاصيل التقنية

### 1) الأساس المنفذ

| العنصر | التنفيذ |
|---|---|
| تطبيق Celery مركزي | config/celery.py: namespace CELERY_ + autodiscover للوحدات |
| الوسيط | Redis (CELERY_BROKER_URL قاعدة 1 · النتائج قاعدة 0 من البيئة) — مرجع ملاحظة ترخيص Redis في D-01 |
| مهمة مرجعية | workers/tasks/health_tasks.py: workers.health.ping (دورة حياة كاملة: طابور→عامل→نتيجة) — لا أعمال |
| اختبارات | CELERY_TASK_ALWAYS_EAGER=True في testing (تنفيذ فوري بلا وسيط) |
| حاويات | خدمة celery-worker في docker-compose مع healthcheck |

### 2) قواعد المهام المستقبلية (ملزمة عند أول مهمة أعمال)

| القاعدة | السياسة |
|---|---|
| Retry Strategy | إعادة بمسارات أسية (max_retries محدودة لكل مهمة) — لا إعادة لا نهائية |
| Idempotency | كل مهمة قابلة للتكرار بأمان (مفاتيح تعريف أو upsert) — شرط دمج |
| Failure Handling | فشل مسجل بمعرف الطلب؛ DLQ/إعادة جدولة يدوية قرار تشغيلي لاحق |
| Task Monitoring | أسماء موحدة + سجلات منظمة؛ منصة مراقبة مهام بسجل اعتماد |
| Task Location | المهام في workers/tasks أو وحدة أصحابها عبر autodiscovery — لا منطق أعمال في Signals |
| المزامنة | العمليات الحرجة المتزامنة في Application Layer؛ Celery للثقيل فقط |

### 3) قيد النطاق

**لا Business Tasks في Phase 10.5** (§13 حرفياً) — المهمة الوحيدة الموجودة مرجعية تشغيلية.

## الاعتماديات

- [health-checks.md](health-checks.md) · [django-configuration.md](django-configuration.md).
- [../../../infrastructure/docker/docker-compose.yml](../../../infrastructure/docker/docker-compose.yml) — celery-worker.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق Background Processing Design | الأساس المنفذ + القواعد الست |

## المراجع

1. خطة MVB-PH10.5 (§13).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
