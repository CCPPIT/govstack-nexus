# متطلبات تطوير قاعدة البيانات (Database Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات تطوير قاعدة البيانات |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد المتطلبات الوظيفية للقاعدة (§8 — FR-DB-001..010) واستراتيجية بيئتها (§8.2) — **"الاختيار مؤجل إلى مرحلة Database Environment Engineering بعد دراسة احتياجات الجهاز وسهولة الإدارة والأمان"** (حرفياً).

## النطاق

المتطلبات العشرة بمقابلة الأدلة والخيارات الثلاثة المؤجلة — بلا إنشاء قواعد أو مستخدمين أو جداول (§26 حرفياً).

## التفاصيل التقنية

### المتطلبات الوظيفية (§8.1 حرفياً — FR-DB-001..010)

| المعرف | المتطلب الحرفي | الدليل الفعلي / الحالة |
|---|---|---|
| FR-DB-001 | دعم PostgreSQL | postgres:16-alpine بحاوية التطوير (Proposed — §3.1) |
| FR-DB-002 | اتصال Backend بقاعدة البيانات | POSTGRES_HOST=postgres عبر env_file — قائم بcompose |
| FR-DB-003 | عزل Development Database | حجم nexus_pgdata مستقل + settings/development.py |
| FR-DB-004 | توفير Testing Database | SQLite :memory: بtesting.py — عزل كلي حي |
| FR-DB-005 | دعم Database Migrations | ترحيل وحيد 0001_initial كما هو — أي جديد بمراجعة وموافقة |
| FR-DB-006 | دعم Referential Integrity | قيود ORM (موديلات القائمة) وقدرات PostgreSQL القاعدةية |
| FR-DB-007 | دعم Transaction Testing | ISA transaction-ownership (سجلات 10.8) + ATOMIC_REQUESTS نمط التطوير |
| FR-DB-008 | دعم Backup & Restore Testing | **فجوة مسجلة** — سياسة مستقبلية (DER-007 قاعدة §8.3 المرحلة 11) |
| FR-DB-009 | حماية بيانات الاتصال | .env مجهول + .gitignore + رفض-إقلاع الإنتاج — صفر أسرار مدققاً |
| FR-DB-010 | دعم مراجعة Query Performance | امتدادا pg_trgm/unaccent بقاعدة التطوير (init.sql) — مراقبة الأداء مستقبلية (DER-018) |

### استراتيجية بيئة القاعدة (§8.2 حرفياً — مؤجلة)

| الخيار | الحالة |
|---|---|
| Local Native Installation | خيار معلق |
| Docker Container | الخيار القائم فعلياً بحاوية compose — **يبقى مقترحاً حتى القرار** |
| Remote Development Service | خيار معلق (يتطلب حسابات سحابية — محظور §26) |

**"الاختيار مؤجل إلى مرحلة Database Environment Engineering بعد دراسة احتياجات الجهاز وسهولة الإدارة والأمان"** — وسؤالا §23 ("هل سيعمل PostgreSQL محلياً أم داخل Docker؟") مسجلان بـ[DERA-016](open-decisions-register.md) — **يجب عدم افتراض الإجابة**.

## الاعتماديات

[بيئة القاعدة DEA-005](../database-environment-specification.md) · [ADR-11108 القاعدة المحلية](../../../decisions/ADR-11108-local-database-strategy.md) · [DERA-008 الخدمات المحلية](local-services-requirements.md).

## معايير القبول

- **AC-06**: توثيق Database Requirements — العشرة والاستراتيجية المؤجلة أعلاه.
- الحرفية الصريحة §8.3 (المرحلة 11): لا إنشاء قواعد أو مستخدمين أو جداول — محقق آلياً (ترحيل وحيد · init.sql كما هو).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
