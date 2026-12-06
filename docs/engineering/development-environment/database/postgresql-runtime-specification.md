# مواصفة تشغيل PostgreSQL — PostgreSQL Runtime Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تشغيل PostgreSQL (DBE-002 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق معمارية تشغيل PostgreSQL (§5) — "محرك قواعد البيانات العلائقية المقترح" — دون تثبيت أو إنشاء (§25).

## النطاق

المسؤولية ونطاقات البيانات §5.1 + المعمارية §5.2 + استراتيجية الإصدار §5.3 — بجرد فعلي.

## التفاصيل التقنية

### 1) نطاقات البيانات المحتملة العشرة (§5.1)

User Accounts · Organizations · Provider Profiles · Marketplace Catalog · Building Block Metadata · Software Products · Product Versions · Compliance Assessments · Workflow Records · Audit Metadata — **"هذه أمثلة على نطاقات بيانات محتملة، وليست جداول معتمدة أو نماذج منفذة"** (حرفياً) — الفعلي: نموذج واحد منفذ (User بطبقة persistence) — البقية قرارات وحدات مستقبلية (BE-007).

### 2) المعمارية (§5.2) — التدفق السباعي مطبَّق فعلاً

GOVSTACK NEXUS → Django Backend → Django ORM → Database Driver (psycopg 3) → PostgreSQL Connection (POSTGRES_* من البيئة) → PostgreSQL Database (govstack_nexus بcompose) → Persistent Storage (**nexus_pgdata** volume دائم).

### 3) استراتيجية الإصدار (§5.3) — التحقيقات الستة

1. الدعم الرسمي → 2. التوافق مع Django (django.db.backends.postgresql) → 3. التوافق مع Python Driver (psycopg 3) → 4. توافق أدوات الإدارة → 5. سياسات التحديث والدعم → 6. توافق بيئة Docker عند استخدامها.

**"لا يتم اختيار رقم إصدار نهائي دون Compatibility Audit"** (حرفياً) — والقائم: **postgres:16-alpine** بcompose (الصورة الرسمية الخفيفة — تعليق الملف الحرفي) + ADR-1107 (المرحلة 11: "خدمة postgres:16-alpine بحاوية compose") — الرقم النهائي: ADR-1380 (Pending) بخطة التدقيق الموحدة [compatibility-audit-plan.md](compatibility-audit-plan.md).

### 4) الحدود

لا تثبيت PostgreSQL محلياً أو تحديث الصورة (§25) · لا إنشاء قواعد (§25) · الصورة القائمة تعمل كما هي.

## الاعتماديات

[hosting-strategy.md](hosting-strategy.md) · compose (postgres service) · قراري ADR-1380/1384 · [../database-environment-specification.md](../database-environment-specification.md).

## معايير القبول

AC-02 (استراتيجية PostgreSQL موثقة) — هذا الملف · AC-03 (استراتيجية الإصدار مقيَّمة) — التحقيقات الستة + ADR-1380.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) — بنية الحاويات · [database-readiness-report.md](database-readiness-report.md) — DBE-020.
