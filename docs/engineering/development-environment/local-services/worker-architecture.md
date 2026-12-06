# معمارية عامل المهام الخلفية — Worker Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية العامل (LS-004 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق معمارية العامل (§6) — **Decision: CONDITIONAL — PENDING APPROVAL** (§6.5 حرفياً) — دون تشغيل Workers جديد (§24: Worker Setup NOT AUTHORIZED).

## النطاق

الأمثلة السبعة §6.1 + التقنية §6.2 + المعمارية §6.3 + المسؤوليات §6.4 + الحوكمة §6.5 — بجرد فعلي.

## التفاصيل التقنية

### 1) أمثلة الاستخدام المحتملة السبعة (§6.1)

إرسال الإشعارات · معالجة الملفات · استيراد بيانات المنتجات · مزامنة بيانات Building Blocks · معالجة نتائج Compliance Assessments · عمليات تكامل طويلة · تحليل غير فوري — **"هذه أمثلة لحالات استخدام محتملة وليست وظائف منفذة"** (حرفياً) — المهمة الوحيدة القائمة: workers.health.ping (مرجعية صحية — بلا منطق أعمال).

### 2) التقنية والمعمارية (§6.2/§6.3) — القائم يطابق التدفق الثماني

Frontend → Django API → Application Use Case → Task Queue → Message Broker (Redis قاعدة 1) → Celery Worker (nexus-celery: `celery -A config worker -l info` — تعليق compose الحرفي) → Task Execution → Database/External Service — مع autodiscover_tasks (config/celery.py) وEAGER بالاختبار (testing.py).

### 3) مسؤوليات العامل السبع (§6.4) — الحالة

Execute Background Tasks (البنية قائمة — ping الحي) · Handle Retries (بلا سياسة معتمدة — بقرار ADR-1420) · Record Task Failures (سجلات JSON الموحدة) · Support Task Monitoring (README monitoring معلن — Flower/Prometheus مؤجلة) · Avoid Duplicate Processing (بلا آلية قائمة) · Handle Idempotency (بلا تصميم قائم) · Respect Task Timeouts (بلا قيم — "لا أرقام قبل الحمل" عرف BE-009).

### 4) الحوكمة الثمانية (§6.5) — معلقة بقرار ADR-1420

Task Naming Convention (نمط واحد قائم: workers.health.ping) · Retry Policy · Maximum Retry · Timeout Policy · Idempotency Strategy · Failure Handling · Task Monitoring · Queue Separation (طابير مفردة حالياً).

**والحرفية الحاكمة: "لا يجوز تنفيذ عملية مالية أو حكومية حساسة بطريقة غير مضمونة التكرار دون تصميم واضح للـ Idempotency والـ Transaction Boundaries"** (§6.5 حرفياً) — قيد مستمر لأول مهمة أعمال فعلية.

### 5) الحدود

لا تشغيل workers جديد ولا مهام أعمال (§24) · الإعلان القائم (compose + health_tasks) يتجمد كما هو — التسليم التشغيلي الكامل برهان قرار ADR-1420 و11.1.7.

## الاعتماديات

[redis-architecture.md](redis-architecture.md) · [../backend/background-processing-assessment.md](../backend/background-processing-assessment.md) — BE-012 · قراري ADR-1420/1421.

## معايير القبول

AC-04 (حاجة العامل مقيَّمة) — السبعة بالحالة والحرفية.

## المراجع

- [scheduling-specification.md](scheduling-specification.md) — LS-005 · [observability-specification.md](observability-specification.md) — LS-014.
