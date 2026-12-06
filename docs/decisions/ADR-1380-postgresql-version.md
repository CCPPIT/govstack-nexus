# ADR-1380: إصدار PostgreSQL (PostgreSQL Version)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1380 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§5.3 التحقيقات الستة و**"لا يتم اختيار رقم إصدار نهائي دون Compatibility Audit"** حرفياً — والقائم: **postgres:16-alpine** بcompose (الصورة الرسمية الخفيفة — تعليق حرفي) + سلف المرحلة 11: ADR-1107 ("خدمة postgres:16-alpine بحاوية compose") + توافق حي مع Django (backend postgresql) وpsycopg 3 — و§25: تثبيت PostgreSQL محظور.

## بيان المشكلة (Problem)

أي إصدار PostgreSQL يُعتمد رسمياً وما سياسة التحديث والدعم؟

## محددات القرار (Decision Drivers)

التحقيقات الستة حرفياً (الدعم الرسمي · Django · psycopg · أدوات الإدارة · سياسات التحديث · توافق Docker) · 16 القائمة حية · §25 · خطة التدقيق الموحدة (DBE-019).

## البدائل (Alternatives)

1. **قفل ==16 فوراً** — مرفوض جزئياً: الحرفية تمنع قبل التدقيق — الرقم النهائي بقرار.
2. **الترقية لأحدث فوراً** — مرفوض: §25 + مراجعة سياسات التحديث والدعم.
3. **إصدار قديم للتوافق** — مرفوض: يتخلى عن القائم الحي وقيوده الأمنية.

## القرار المقترح (Proposed Decision)

**PostgreSQL 16** أساس الاعتماد (بالصورة القائمة postgres:16-alpine) — والحسم الرقمي النهائي بتدقيق التوافق الموحد (التحقيقات الستة) — أي ترقية كبرى بقرار مستقبلي بعد مراجعتها — التفصيل: [DBE-002](../engineering/development-environment/database/postgresql-runtime-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالجسد الحي والسلف المعتمد. سلبية: القفل الرقمي معلق — التحديث بقرار.

## المخاطر (Risks)

Version Incompatibility (High — §24) — Compatibility Audit تعالج.

## الأثر الأمني (Security Impact)

إصدار مدعوم يلقي التصحيحات — Patch Management (DBE-015).

## الأثر التشغيلي (Operational Impact)

compose والصورة القائمة بلا تغيير — الاستمرارية محفوظة (nexus_pgdata).

## الأثر على الاختبار (Testing Impact)

22 اختباراً حية (على :memory:) + توافق المخطط يتحقق عند الترحيل على القاعدة الحية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-002](../engineering/development-environment/database/postgresql-runtime-specification.md).
