# مواصفة اتصال Django بقاعدة البيانات — Django Connectivity Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة اتصال Django (DBE-008 — §11) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق تكامل Django ORM مع PostgreSQL (§11) — دون إنشاء Models جديدة (§25: إنشاء Django Models محظور).

## النطاق

معمارية التكامل §11.1 + متطلبات الاتصال §11.2 (التسعة) + استراتيجية المشغل §11.3 (المراجعات الخمسة) — بجرد فعلي.

## التفاصيل التقنية

### 1) معمارية التكامل (§11.1) — التدفق السباعي مطبَّق فعلاً

Django Application → Database Configuration (settings ×3) → Django ORM → PostgreSQL Driver (psycopg 3) → PostgreSQL Server (compose أو بيئة النشر) → Database — والفروق البيئية: development (postgresql محلياً) · testing (**بلا خادم — :memory:**) · production (إلزامي من البيئة).

### 2) متطلبات الاتصال التسعة (§11.2) — الدليل الفعلي

| المتطلب | الدليل |
|---|---|
| Database Host | POSTGRES_HOST (development: localhost افتراضياً · compose: postgres) |
| Database Port | POSTGRES_PORT=5432 (المنفذ القياسي — compose 5432:5432) |
| Database Name | POSTGRES_DB=govstack_nexus |
| Database User | POSTGRES_USER=nexus_dev |
| Authentication Method | كلمة مرور (POSTGRES_PASSWORD) — مصادقة بديلة مستقبلية بقرار |
| Connection Timeout | بلا قيمة صريحة قائمة (افتراضيات Django) — تقييم بقرار ADR-1389 |
| SSL Strategy | "تقييم SSL/TLS وفق بيئة التشغيل" (§17) — محلي بلا SSL · إنتاج بقرار ADR-1398 |
| Connection Lifecycle | CONN_MAX_AGE=60 بالإنتاج (إعادة استخدام دقيقة) — التفصيل DBE-009 |
| Error Handling | repository_errors.py + معالج الاستثناءات الموحد |

**"يجب ألا تحتوي Source Code على بيانات الاتصال السرية"** (حرفياً) — منفذ: os.environ حصراً + production بقاموس os.environ[...] الإلزامي (بلا defaults) — فحص آلي مستمر (صفر سلاسل اتصال بالكود).

### 3) استراتيجية المشغل (§11.3) — المراجعات الخمسة

Psycopg هو المرشح (§11.3 حرفياً) — والقائم **psycopg[binary]>=3.2,<4** (psycopg 3 بالثنائيات) — مراجعاته: Python Compatibility (3.12/3.13 حية) · PostgreSQL Compatibility (16) · **Windows Installation Requirements** (الثنائيات الجاهزة تتجنب البناء المحلي — تعليق pyproject) · Django Compatibility (backend postgresql حي) · Deployment Compatibility (backend.Dockerfile) — القرار النهائي: ADR-1384 (Pending) وفق BE-011.

## الاعتماديات

[connection-management-specification.md](connection-management-specification.md) · [configuration-specification.md](configuration-specification.md) · قراري ADR-1384/1389 · BE-008 (11.1.4 — المواصفة السابقة للاتصال).

## معايير القبول

AC-09 (متطلبات اتصال Django موثقة) — التسعة بالأدلة · AC-10 (توافق المشغل مراجع) — المراجعات الخمسة.

## المراجع

- [../backend/database-connectivity-specification.md](../backend/database-connectivity-specification.md) — BE-011 (السابقة) · [testing-specification.md](testing-specification.md) — DBE-014.
