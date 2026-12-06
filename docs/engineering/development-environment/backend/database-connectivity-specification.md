# مواصفة اتصال قاعدة البيانات — Database Connectivity Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة اتصال قاعدة البيانات (BE-011 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق بيئة اتصال PostgreSQL (§13) — **"لن يتم تصميم أو إنشاء Database Models في هذه المرحلة؛ فهذا نطاق مراحل أخرى"** (حرفياً — والمرحلة التالية 11.1.5 هي بيئة القاعدة الكاملة).

## النطاق

مسؤوليات Backend الست + ما يجب تحديده الستة — بجرد فعلي — دون إنشاء قاعدة (§25: إنشاء PostgreSQL Database محظور).

## التفاصيل التقنية

### 1) مسؤوليات Backend الست — الدليل الفعلي

| المسؤولية | الدليل |
|---|---|
| Database Connection | development.py: django.db.backends.postgresql بPOSTGRES_* من البيئة |
| ORM Integration | Django ORM بطبقة persistence حصراً (models.py + repositories) |
| Transaction Management | عرف المستودع (ATOMIC_REQUESTS غير مفعل — Transactions بUse Cases عند الحاجة) |
| Migration Management | migrations/0001_initial.py القائمة — لا جديد (§25) |
| Connection Configuration | POSTGRES_HOST/PORT/DB/USER/PASSWORD بقيم افتراضية تطويرية |
| Database Error Handling | repository_errors.py + nexus_exception_handler الموحد |

### 2) ما يجب تحديده — الستة

| البند | الحالة |
|---|---|
| Database Driver | **psycopg[binary]>=3.2,<4 قائم** (psycopg 3 بالثنائيات — تعليق pyproject) — قرار ADR-1370 Pending |
| Connection Strategy | الإعدادات ×3 بيئات قائمة — التجميع معلق بالتقييم |
| Local Development Configuration | compose: postgres:16-alpine + nexus_pgdata + pg_isready |
| Testing Database Strategy | **:memory: SQLite بtesting.py** — سرعة وعزل كاملان |
| Migration Workflow | أمر manage.py makemigrations/migrate موثق — لا توليد الآن |
| Connection Pooling Assessment | **معلق بالتقييم حرفياً** — بقرار 11.1.5/النشر |

### 3) الحدود

لا Models جديدة · لا Migrations جديدة · لا إنشاء قاعدة فعلي (§25) — ما هو قائم (0001_initial.py) يوثق كما هو — التفصيل التشغيلي للقاعدة نفسها: **11.1.5 Database Environment Architecture Engineering** (§27).

## الاعتماديات

[../database-environment-specification.md](../database-environment-specification.md) — الأم · database/init/01-init.sql (pg_trgm + unaccent) · قراري ADR-1370 · BE-012 (Redis/Mediation).

## معايير القبول

AC-12 (متطلبات اتصال PostgreSQL معرفة) — الستة + الست بجرد فعلي.

## المراجع

- [testing-specification.md](testing-specification.md) — BE-014 (استراتيجية قاعدة الاختبار).
- [backend-readiness-report.md](backend-readiness-report.md) — BE-020.
