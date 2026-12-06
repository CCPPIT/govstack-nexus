# مواصفة أتمتة اختبارات الخادم — Backend Test Automation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أتمتة الخادم (D-111404 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111404 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق أتمتة اختبارات الخلفية (§6) — طبقاتها الخمس — بجرد فعلي غني بالبنية الحية.

## النطاق

المرشحون الثمانية · الطبقات الخمس · الجرد.

## التفاصيل التقنية

### 1) المرشحون (§6.1 — الثمانية)

pytest · pytest-django · Factory Boy · Faker · Coverage.py · Hypothesis · pytest-mock · Testcontainers — والجسد: **pytest + pytest-django مثبتان فعلاً** (dev trio — 22 passed) والستة الباقية غير مثبتة (فحص آلي — نمط matrix السلفية).

### 2) طبقات الاختبار (§6.2 — A..E) والجرد الحي

**A. Domain Unit** (بلا ORM/PostgreSQL/HTTP — **الحي نمطاً: test_user_entity.py منفذ فعلاً**) · **B. Application** (Use Cases — **الحي نمطاً: test_register_user.py منفذ فعلاً**) · **C. Infrastructure** (Repositories · Persistence · ORM · Adapters · Storage · Event Handlers) · **D. API** (Status Codes · Validation · Schema · AuthN/AuthZ · Pagination · Filtering · Errors · Rate Limiting) · **E. Transaction and Concurrency** (Transactions · Rollback · Duplicate Submission Prevention · Concurrent Review · Optimistic Locking · Integrity) — **والجسد الحي الغني**: شجرة tests بفئاتها الخمس قائمة فعلاً (unit ×7 py حية · architecture ×3 py حية · **contract · integration · functional — README placeholders حصراً بلا اختبارات** — فحص آلي) — والفئات الثلاث الفارغة امتلاؤها بقرارات أدواتها (§26: لا إنشاء اختبارات).

## الاعتماديات

[backend-testing-specification.md](../backend-testing-specification.md) — D-111204 السلفي · [integration-orchestration.md](integration-orchestration.md) — D-111406 · قرار ADR-111403.

## معايير القبول

AC-04 (تحديد استراتيجية Backend Testing) — الثمانية والخمس بالجرد الحي.

## المراجع

- [../../../../../apps/backend/tests/](../../../../../apps/backend/tests/) — البنية الحية · [api-contract-testing.md](api-contract-testing.md) — D-111405 · قرار ADR-111403.
