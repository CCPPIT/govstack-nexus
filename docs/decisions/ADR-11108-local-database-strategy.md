# ADR-11108: استراتيجية قاعدة البيانات المحلية (Local Database Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11108 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§8.1: "PostgreSQL هو الخيار المقترح للتخزين العلائقي" — والفعلي: postgres:16-alpine بحاوية compose (nexus_pgdata · healthcheck) + SQLite :memory: للاختبارات (testing.py) + init/01-init.sql بامتدادا pg_trgm/unaccent للتطوير فقط.

## بيان المشكلة (Problem)

أي محرك لكل بيئة (تطوير/اختبار) وكيف يبقى الفصل صارماً دون إنشاء قواعد أو مستخدمين أو جداول جديدة؟

## محددات القرار (Decision Drivers)

§8.2 (فصل البيئات الأربع) · §8.3 الحرفية الصريحة ("لا يتم إنشاء قواعد بيانات أو مستخدمين أو جداول في هذه المرحلة") · ISA-005 (ORM معلمي) · §21.

## البدائل (Alternatives)

1. **PostgreSQL للاختبارات أيضاً** — مرفوض الآن: يحتاج خدمة حية بCI وتعقيد بلا حاجة مثبتة — القرار سابق معتمد (SQLite) ويُراجع عند حاجة تكاملية مثبتة.
2. **MySQL/MongoDB** — مرفوضان: يخالفان الخيار المقترح §8.1 وقرارات 10.x.
3. **إنشاء مستخدمي قواعد متعددين الآن** — مرفوض: §8.3 حرفياً و§21.

## القرار المقترح (Proposed Decision)

PostgreSQL 16 بحاوية التطوير (كما هو) + SQLite :memory: بالاختبارات (كما هو) + staging/production placeholders بلا قواعد — وأي قاعدة/مستخدم/جدول جديد يسبقه اعتماد صريح — التفصيل: [DEA-005](../engineering/development-environment/database-environment-specification.md).

## العواقب (Consequences)

إيجابية: اختبارات سريعة معزولة (22 حية) · تطوير قريب من الإنتاج بمحرك واحد. سلبية: اختلاف سلوك SQLite/PostgreSQL الحدي — يضبطه الاعتماد على ORM المعلمي حصراً.

## المخاطر (Risks)

ملامس خاصة بPostgreSQL تتسرب للاختبار — ISA-005 وفاحص المعمارية يمنعان.

## الأثر الأمني (Security Impact)

بلا بيانات حقيقية حساسة في الاختبارات (§8.3) — Connection Strings محمية ب.env المجهول.

## الأثر التشغيلي (Operational Impact)

صعود القاعدة بأمر واحد (docker:up) وفحص جاهزية آلي (service_healthy).

## الأثر على الاختبار (Testing Impact)

العزل الحي: صفر شبكة وصفر قاعدة خارجية بالاختبارات — ثبات كامل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-005](../engineering/development-environment/database-environment-specification.md).
