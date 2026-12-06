# مواصفة اختبار قاعدة البيانات — Database Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار قاعدة البيانات (D-111205 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111205 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق معمارية اختبار قاعدة البيانات (§7) — بالحرفية الحاكمة: **"لا ينبغي الاعتماد على SQLite وحدها لإثبات صحة سلوك خاص بـ PostgreSQL"** — بجرد فعلي للوضع الحالي وفجوته الموثقة.

## النطاق

الأهداف العشرة · الاستراتيجية · العزل · الفجوة.

## التفاصيل التقنية

### 1) أهداف اختبار القاعدة (§7.1 — العشرة)

Schema Integrity · Foreign Key Constraints · Unique Constraints · Index Behavior · Transactions · Rollbacks · Query Correctness · Concurrent Updates · Data Isolation · Migration Safety — والجسد: ترحيل واحد مجمد (0001_initial) + قيود المخطط بالSQL الحي (01-init.sql) — والتحقق الآلي الكامل بقرار ADR-111206.

### 2) استراتيجية قاعدة الاختبار (§7.2 — الأربعة + الاتجاه)

Dedicated PostgreSQL Test DB (بيئة قريبة من الإنتاج — تحتاج إدارة وعزل) · Disposable PostgreSQL Container (قابلة لإعادة الإنشاء — تحتاج Container Runtime) · SQLite (بسيطة وسريعة لبعض الاختبارات — **قد تختلف عن PostgreSQL**) · Managed Test Database (إدارة خارجية — تحتاج حماية وتكلفة) — **Proposed Direction الحرفي: "استخدام PostgreSQL للاختبارات التي تعتمد على خصائص PostgreSQL الفعلية، مع إمكانية استخدام بدائل أسرع لاختبارات لا تعتمد على قاعدة البيانات، بعد تقييم التوافق"** — والحرفية الحاكمة: **"لا ينبغي الاعتماد على SQLite وحدها لإثبات صحة سلوك خاص بـ PostgreSQL"**.

### 3) الجسد الحي والفجوة الموثقة

testing.py: `":memory:"` (SQLite) + CELERY_TASK_ALWAYS_EAGER = True + MD5PasswordHasher + DEBUG=False — **عزل جذري مثالي لاختبارات الوحدات** (لا قاعدة دائمة تلمس — Cleanup بنيوياً آمن) — **والفجوة الموثقة**: لا PostgreSQL integration tests (لا Testcontainers ولا PG Test DB — فحص آلي — §27: تشغيل PostgreSQL Containers محظور) — سلوك PG الخاص (JSONB · قيود · Concurrency) غير مختبر فعلياً — القرار: ADR-111206 (طبقة PG integration بعد البوابة — نمط Disposable Container المرشح بلا Docker daemon حالياً) — متسق مع قاعدة "بدائل أسرع لاختبارات لا تعتمد على القاعدة".

### 4) عزل قاعدة الاختبار (§7.3 — السبعة)

Transaction Rollback · Database Reset Strategy · Test Data Isolation · Parallel Test Isolation · Unique Test Database Names · Safe Cleanup · Migration Validation — والحرفية الحاكمة: **"يجب عدم تنفيذ عمليات Cleanup على أي قاعدة بيانات غير مخصصة للاختبار"** — مطلقة (قاعدة الحماية السلفية: "Database Data: Never Automatically Delete" — LDW-010) — والجسد: :memory: يُبنى ويهدم بكل دورة اختبار (العزل السبعة يوفيها بنيوياً للوحدات) — والتوازي (§17.3) بقرار.

## الاعتماديات

[backend-testing-specification.md](backend-testing-specification.md) — D-111204 · [test-isolation-policy.md](test-isolation-policy.md) — D-111208 · [../database/database-tools-specification.md](../database/database-tools-specification.md) — DBE السلفي · قرار ADR-111206.

## معايير القبول

AC-05 (تحديد استراتيجية Database Testing) — الأربعة والاتجاه والحرفية والفجوة.

## المراجع

- [../../../../apps/backend/config/settings/testing.py](../../../../apps/backend/config/settings/testing.py) — الحي · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE-005 · قرار ADR-111206.
