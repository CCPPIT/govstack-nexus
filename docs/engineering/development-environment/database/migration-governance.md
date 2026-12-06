# حوكمة الترحيلات — Migration Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة الترحيلات (DBE-011 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق حوكمة تغييرات Schema (§14) — "في Django تتم إدارة ذلك من خلال Django Migrations" — دون إنشاء Migrations جديدة (§25 حصراً).

## النطاق

الحوكمة §14.2 (السبعة) + سير العمل §14.3 — بجرد فعلي للترحيل القائم.

## التفاصيل التقنية

### 1) الحوكمة السبعة (§14.2) — حالة كل بند

1. Migration Creation Policy → التوليد فقط من نماذج الطبقة (persistence حصراً) بأمر makemigrations داخل البيئة **مبدأ قائم** · 2. Migration Review → مراجعة PR إلزامية + "لا ينبغي تعديل Migration سبق تطبيقها على بيئة مشتركة أو إنتاجية دون إجراء مراجعة هندسية مناسبة" (§14.3 حرفياً) **قاعدة ملزمة** · 3. Migration Testing → الاختبار على :memory: تلقائياً (pytest-django يطبق الترحيلات على قاعدة الاختبار) **منفذ** · 4. Migration Ordering → الترقيم التسلسلي Django القياسي (0001 القائم) **قائم** · 5. Schema Compatibility → التوافق مع القاعدة الحية قبل الدمج **مبدأ** · 6. Rollback Strategy → عكس الترحيل (migrate app zero) عند الحاجة بمراجعة — بلا حذف ملفات **مبدأ** · 7. Deployment Migration Strategy → compose القائم يطبق `python manage.py migrate --noinput` عند الإقلاع (تعليق الخدمة الحرفي) — واستراتيجية النشر الكاملة بقرار نشر **قائمة جزئياً**.

### 2) سير العمل (§14.3) — الخطوات السبع

Domain/Data Model Change → Migration Generation (makemigrations) → Migration Review (PR) → Migration Test (:memory:) → Schema Validation (migrate على بيئة التطوير) → Approval (بوابة PR) → Controlled Application (بيئات مرتبة — compose يطبقها تلقائياً للتطوير).

### 3) الجرد الفعلي

ملف ترحيل واحد: **modules/identity_access/infrastructure/persistence/migrations/0001_initial.py** — أُنشئ بمراحل معتمدة سابقة — لا تعديل عليه ولا ترحيلات جديدة (§25) — وruff يستبعد migrations ("الترحيلات المولّدة تلقائياً" — تكوين pyproject).

## الاعتماديات

[../backend/backend-structure-specification.md](../backend/backend-structure-specification.md) · [testing-specification.md](testing-specification.md) · قرار ADR-1391 (Proposed).

## معايير القبول

AC-13 (حوكمة الترحيل معرفة) — السبعة والسير بالحالة — تخفيف Migration Conflicts (High).

## المراجع

- [../backend/database-connectivity-specification.md](../backend/database-connectivity-specification.md) — BE-011 · [database-readiness-report.md](database-readiness-report.md).
