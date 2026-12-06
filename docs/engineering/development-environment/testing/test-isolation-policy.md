# سياسة عزل الاختبارات — Test Isolation Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | عزل الاختبارات (D-111208 — §4.2 و§7.3 و§17.3) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111208 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق عزل بيئات واختبارات (§4.2 · §7.3 · §17.3) — بالمطلقات الحرفية الثلاث — بجرد فعلي للعزل الجذري المنفذ.

## النطاق

العزل البيئي السبعة · استراتيجيات العزل السبعة · التوازي.

## التفاصيل التقنية

### 1) العزل البيئي (§4.2 — السبعة المطلقة)

يجب ألا تشترك Testing مع Production في: **Database Instances · Credentials · Storage Buckets · Authentication Secrets · External Service Accounts · Queues · Cache Namespaces** — والجسد يوفيها جذرياً: testing.py بلا PostgreSQL أصلاً (:memory:) وبلا credentials [مطلوب] وبلا Redis حقيقي (EAGER — لا وسيط) وبلا أسرار — ومبدأ base.py "الأساس فارغ بأمان" (CFG سلفاً) — وسلسلة environment-isolation (DBE-005) والفصل الحاسم سلفاً.

### 2) منع بيانات المواطنين (§4.2 — الحرفية)

**"يجب كذلك منع استخدام بيانات المواطنين الحقيقية في الاختبارات إلا وفق سياسة قانونية وأمنية معتمدة"** — والجسد: صفر بيانات حقيقية (synthetic حصراً — D-111207).

### 3) استراتيجيات العزل (§7.3 — السبعة)

Transaction Rollback · Database Reset Strategy · Test Data Isolation · Parallel Test Isolation · Unique Test Database Names · Safe Cleanup · Migration Validation — والجسد الحي: :memory: يبنى ويهدم بكل دورة (Reset بنيوي) · pytest-django يدير العزل · بلا migrations مؤذية (ترحيل واحد مجمد) — والCleanup — بالحرفية: **"يجب عدم تنفيذ عمليات Cleanup على أي قاعدة بيانات غير مخصصة للاختبار"** (متسقة مع "Database Data: Never Automatically Delete" — LDW-010 السلفي).

### 4) التوازي (§17.3 — بالحرفية)

التقييم الخماسي (Test Sharding · Parallel Workers · Database Isolation per Worker · CI Resource Limits · Shared Service Contention) — والحرفية الحاكمة: **"لا يجوز تشغيل اختبارات متوازية على قاعدة بيانات مشتركة دون ضمان عزل البيانات والمعاملات"** — والجسد: تشغيل تسلسلي حياً (pytest -q — بلا توازي قاعدة مشتركة) — والتوازي المستقبلي (Workers ب:memory: مستقل لكل worker نمطاً) بقرار ADR-111210.

## الاعتماديات

[database-testing-specification.md](database-testing-specification.md) — D-111205 · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE-005 · [../workflow/shutdown-cleanup-design.md](../workflow/shutdown-cleanup-design.md) — LDW-010 · قرار ADR-111210.

## معايير القبول

AC-09 (تحديد Test Isolation Strategy) — السبعة والسبعة والتوازي بالمطلقات.

## المراجع

- [../../../../apps/backend/config/settings/testing.py](../../../../apps/backend/config/settings/testing.py) — العزل الحي · [phase-readiness-report.md](phase-readiness-report.md) — Shared Database State (§26) · قرار ADR-111210.
