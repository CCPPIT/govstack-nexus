# مواصفة اختبار الخلفية — Backend Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار الخلفية (D-111204 — §6 و§9) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111204 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق معمارية اختبار Django/DRF بالطبقات (§6) ومحاكاة الخدمات الخارجية (§9) — بالحرفية: **"هذه قائمة مرشحين؛ لا يلزم اعتمادها جميعاً"** — بجرد فعلي للمنظومة الحية.

## النطاق

المكدس · الطبقات الخمس · Test Doubles · Mocking.

## التفاصيل التقنية

### 1) المكدس (§6.1 — بالجرد الفعلي)

pytest (**Main Python Test Runner — مثبت فعلاً**: dev trio) · pytest-django (**Django Integration — مثبت فعلاً**) · Django Test Client · Factory Boy · Faker · Coverage.py · Hypothesis · Testcontainers — والستة الأخيرة **غير مثبتة** (فحص آلي — بقراراتها) — والحرفية: **"هذه قائمة مرشحين؛ لا يلزم اعتمادها جميعاً"** — و"عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها" (§7.1 سلف CQ-011).

### 2) اختبار Domain (§6.2) — حي

"Domain Layer هي أهم طبقة لاختبار قواعد الأعمال بصورة مستقلة" — والمطلوب السبعة (Entities · Value Objects · Aggregates · Domain Services · Domain Events · Business Invariants · Domain Exceptions) — **والجسد الحي**: `tests/unit/domain/test_user_entity.py` (الكيانات — ضمن 22 passed) — ومثال Business Invariant (InvalidPublicationState) — والحرفية: **"الهدف من المثال هو توضيح اختبار Business Invariant، وليس اعتماد أسماء Classes أو Methods للمشروع"** — والتوسع (Value Objects · Aggregates...) بقرار.

### 3) اختبار Application (§6.3) — حي

Use Cases والتحقق السبعة (Input Validation · Authorization Decisions · Business Flow · Repository Interactions · Domain Event Dispatching · Error Handling · Transaction Boundaries) — **والجسد الحي**: `tests/unit/application/test_register_user.py` (Use Case التسجيل — حي) — والأمثلة السبعة (Register Provider · Create Submission...) أسماء مستقبلية للمنصة لا وحدات قائمة.

### 4) اختبار Infrastructure (§6.4) والحرفية الحاكمة

الأمثلة السبعة (PostgreSQL Repository · Storage Adapter · Email Adapter · BB Adapter · Cache Adapter · Event Publisher · Background Task) — والحرفية الحاكمة: **"يجب عدم الاكتفاء بـ Mocking لكل شيء؛ فبعض المشكلات لا تظهر إلا عند التعامل مع قواعد بيانات أو خدمات حقيقية"** — والجسد: بلا اختبارات infrastructure مستقلة — بقرار ADR-111206 (قاعدة PG حقيقية — Testcontainers بقرار).

### 5) اختبار Presentation (§6.5) — حي جزئياً

العشرة (Endpoints · Request Validation · Response Schemas · Authentication · Authorization · HTTP Status Codes · Pagination · Filtering · Error Responses · Rate Limiting) — **والجسد الحي**: `tests/unit/api/test_observability.py` (health/live/endpoints — حي) + عقود api-v1.yaml — والتوسع (AuthN/AuthZ — D-111209) بقرار.

### 6) Test Doubles (§9.2..9.3 — بالحرفية)

الخمسة (Dummy · Stub · Mock · Fake · Simulator) — والمتى Mocking الخمسة (خدمة خارجية · اتصال مكلف · غير متاحة محلياً · حالات فشل محددة · Timeouts/Retries) — والقاعدة الموازية: **"لكن يجب الاحتفاظ باختبارات تكامل محدودة مع بيئات حقيقية أو معزولة عندما يكون ذلك ضرورياً للتحقق من صحة التكامل"** — و"لا ينبغي أن تعتمد الاختبارات العادية على توفر جميع الخدمات الخارجية" (§9.1) — والجسد: صفر Doubles فعلياً (بلا تكاملات خارجية معتمدة — EXTERNAL فارغة سلفاً) — والاستراتيجية بقرار ADR-111209 والمرحلة 11.1.13.

## الاعتماديات

[database-testing-specification.md](database-testing-specification.md) — D-111205 · [../backend/testing-specification.md](../backend/testing-specification.md) — BE السلفي · [../backend/access-control-specification.md](../database/access-control-specification.md) — IAM · قرارات ADR-111205/111206/111209.

## معايير القبول

AC-04 (تحديد استراتيجية Backend Testing) — الطبقات الخمس بالجسد الحي والحرفيات.

## المراجع

- [../../../../apps/backend/tests/](../../../../apps/backend/tests/) — الحي · [../workflow/testing-workflow-design.md](../workflow/testing-workflow-design.md) — LDW-007 · قرارات ADR-111205/111206/111209.
