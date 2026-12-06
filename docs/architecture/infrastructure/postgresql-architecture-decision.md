# قرار معمارية PostgreSQL (PostgreSQL Architecture Decision)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قرار معمارية قاعدة البيانات PostgreSQL — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-04 |
| **الخرج المرتبط** | ARD-004 — PostgreSQL Architecture Decision (ADR-1071-003) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد قرار قاعدة البيانات: **PostgreSQL — قاعدة واحدة للـ Modular Monolith الأولي**، مع توثيق المبررات والقرارات المعلقة السبعة لموضوع 10.7.2.

## النطاق

- **يشمل:** القرار ومبرراته، حالة التوافق القائمة، القائمة المعلقة.
- **لا يشمل:** اتصال حقيقي أو إعداد بيئات (10.7.2 — بعد الموافقة).

## التفاصيل التقنية

### 1) القرار ومبرراته السبعة (§7)

| المبرر | الأدلة القائمة |
|---|---|
| تقليل التعقيد التشغيلي | Modular Monolith وحدة واحدة منفذة — لا حاجة لفصل الآن |
| ACID Transactions | حدود المعاملات لحالة الاستخدام (DOC-08) تعتمد عليه |
| Constraints وIndexes | حماية التكامل على مستوى القاعدة (فلسفة DOC-05 قاعدة 7) |
| JSONB عند الحاجة | متاح عند أول حاجة موثقة — لا افتراض |
| تكامل Django ORM | مشغل psycopg3 الرسمي في الاعتماديات (10.5 §6) |
| سهولة Dev/Testing | docker-compose postgres:16-alpine + testing SQLite معزول |
| التطور لاحقاً | الفصل ممكن عند مبررات واضحة — دون قرار اليوم |

### 2) حالة التوافق المرجعية

psycopg[binary]>=3.2 معلن في pyproject · Docker Compose postgres:16-alpine متوفر · مراجعة إصدار PostgreSQL الفعلية (لبيئات النشر) ضمن 10.7.2 حصراً — لا اتصال في هذه المرحلة (Migrations NOT AUTHORIZED).

### 3) القرارات المعلقة السبعة (→ 10.7.2 — مؤجلة رسمياً D-22)

Database Naming Strategy · Schema Strategy · Multi-Tenancy Strategy · Connection Management · Backup Strategy · Retention Policy · Encryption Requirements — **لا افتراض أي منها** (Shared/Schema-per-Tenant/Database-per-Tenant كلها معلقة قبل مراجعة العزل والحوكمة).

## الاعتماديات

- [data-ownership-model.md](data-ownership-model.md) · [../../backend/database-connection.md](../../backend/database-connection.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — D-22.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مراجعة PostgreSQL Strategy | القرار + المبررات + المعلقات السبعة الموثقة |

## المراجع

1. خطة MVB-PH10.7.1 (§7).
2. [../../decisions/ADR-1071-003-postgresql-deployment.md](../../decisions/ADR-1071-003-postgresql-deployment.md).
