# ADR-1370: مشغل PostgreSQL (PostgreSQL Driver)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1370 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§13: PostgreSQL قاعدة الـBackend المقترحة — **والقائم**: psycopg[binary]>=3.2,<4 (تعليق pyproject الحرفي: "مشغل PostgreSQL الحديث (psycopg 3) مع الثنائيات الجاهزة") + development.py ENGINE postgresql + compose postgres:16-alpine + testing.py SQLite :memory: — والبديل التاريخي psycopg2 خارج pyproject.

## بيان المشكلة (Problem)

أي مشغل يُعتمد رسمياً (psycopg 3 القائم أم psycopg2) وما استراتيجية قاعدة الاختبار؟

## محددات القرار (Decision Drivers)

psycopg 3 القائم حي · §25 (لا تثبيت · لا إنشاء قاعدة) · بيئة الاختبار المعزولة (:memory:) · 11.1.5 القادمة (بيئة القاعدة الكاملة — §27).

## البدائل (Alternatives)

1. **psycopg2 للرصانة التاريخية** — مرفوض: التراجع عن psycopg 3 القائم بلا حاجة — 3 هو الحديث المعلن.
2. **قفل ==3.2 فوراً** — مرفوض جزئياً: النطاقات أسلوب المستودع — الحسم بالتدقيق.
3. **SQLite بالإنتاج** — مرفوض: PostgreSQL التقنية المعلنة §4 حصراً.

## القرار المقترح (Proposed Decision)

**psycopg 3** المشغل المعتمد-المقترح (بالنطاق القائم >=3.2,<4) — PostgreSQL للإنتاج والتطوير وSQLite :memory: للاختبار حصراً (عزل حرفي) — التفصيل التشغيلي للقاعدة نفسها بمرحلة **11.1.5** (§27) — التفصيل: [BE-011](../engineering/development-environment/backend/database-connectivity-specification.md).

## العواقب (Consequences)

إيجابية: مشغل حديث قائم حي — قرار مؤسس بالجسد. سلبية: القفل الرقمي معلق — Connection Pooling معلق بالتقييم (حرفياً).

## المخاطر (Risks)

Database Test Contamination (High — §24) — قاعدة الاختبار المنفصلة تعالج.

## الأثر الأمني (Security Impact)

مشغل رسمي بنطاق معلن — بيانات الاتصال من البيئة لا الكود.

## الأثر التشغيلي (Operational Impact)

compose (postgres:16-alpine + pg_isready) قائم — لا تغيير.

## الأثر على الاختبار (Testing Impact)

22 اختباراً على :memory: — سرعة وعزل — صفر تلوث.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-011](../engineering/development-environment/backend/database-connectivity-specification.md).
