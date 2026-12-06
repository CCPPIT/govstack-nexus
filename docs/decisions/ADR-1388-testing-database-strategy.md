# ADR-1388: استراتيجية قاعدة بيانات الاختبار (Testing Database Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1388 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§16.2 متطلبات قاعدة الاختبار السبعة — **والقائم منفذ بالكامل**: SQLite :memory: بtesting.py ("قاعدة في الذاكرة تُنشأ وتُحذف مع كل جلسة اختبار" — تعليق حرفي) + MD5 hasher + EAGER + إلزامية testing بpytest ini_options — والفجوة المعروفة: محرك الاختبار (SQLite) ≠ محرك الإنتاج (PostgreSQL) — وBE-014 وثّق العزل بالمرحلة السابقة.

## بيان المشكلة (Problem)

أي استراتيجية قاعدة اختبار تُعتمد رسمياً — بقاء :memory: أم PostgreSQL اختبارياً؟

## محددات القرار (Decision Drivers)

المتطلبات السبعة (كلها منفذة) · §25 (لا قواعد جديدة) · السرعة والعزل الحاليان · فجوة توافق المحرك (pg_trgm/unaccent لا تُختبر على SQLite) · §16.2 بند التحقق من Migrations.

## البدائل (Alternatives)

1. **PostgreSQL اختباري الآن (test DB على compose)** — مرفوض مؤقتاً: §25 + يبطئ الحزمة — يقيَّم بقرار عند أول حاجة توافق محرك.
2. **:memory: نهائياً بلا مراجعة** — مرفوض: فجوة توافق المخططات معلنة — المراجعة إلزامية عند التوسع.
3. **قاعدة اختبار مشتركة بعيدة** — مرفوض: يكسر العزل والسرعة.

## القرار المقترح (Proposed Decision)

**SQLite :memory: استراتيجية الاختبار المعتمدة-المقترحة** كما منفذة (السبعة مغطاة) — مع رفع صريح: الميزات الخاصة بPostgreSQL (امتدادات · أنواع) تُتحقق بقرار مستقبلي (PostgreSQL اختباري بcompose أو مرحلة تكامل) — والتحقق من Migrations يجري فعلاً (pytest-ddjango يطبقها على :memory:) — التفصيل: [DBE-014](../engineering/development-environment/database/testing-specification.md).

## العواقب (Consequences)

إيجابية: سرعة وعزل وتكرار مثبتة (22 passed). سلبية: فجوة المحرك معلنة — تُغلق بقرار عند أول ميزة خاصة بPostgreSQL.

## المخاطر (Risks)

Database Test Contamination (High) — :memory: العابرة تعالج جذرياً.

## الأثر الأمني (Security Impact)

بيانات اختبار اصطناعية عابرة — صفر حساسيات.

## الأثر التشغيلي (Operational Impact)

لا خادم اختبار أصلاً — CI أخف.

## الأثر على الاختبار (Testing Impact)

هذا القرار هو بنية الاختبار — الحزمة الحية شاهده.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-014](../engineering/development-environment/database/testing-specification.md).
