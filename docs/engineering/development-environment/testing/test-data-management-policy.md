# سياسة إدارة بيانات الاختبار — Test Data Management Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بيانات الاختبار (D-111207 — §10 و§21) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111207 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق إدارة بيانات الاختبار (§10) — والمبادئ السبعة والفئات الثمانية والفصل الستي — بجرد فعلي للغياب المنضبط.

## النطاق

المبادئ · الفئات · Fixtures والFactories · الخصوصية.

## التفاصيل التقنية

### 1) مبادئ بيانات الاختبار (§10.1 — السبعة)

**Synthetic** · Deterministic where possible · Reproducible · Isolated · **Privacy-Safe** · Easy to Reset · Representative of business scenarios — والجسد الحي: بيانات الاختبارات الحية synthetic حصراً (entities باختباراتها — بلا بيانات حقيقية إطلاقاً) — والقاعدة السلفية: "synthetic أو منقحة معتمدة" (DBE) + "لا يجوز تخزين أسرار حقيقية داخل... Test Fixtures" (CQ-006 سلفاً حرفياً).

### 2) فئات بيانات الاختبار (§10.2 — الثمانية)

Identity Data (Test Users) · Organization Data (Test Government Organizations) · Provider Data (Test Software Providers) · Catalog Data (Test Building Blocks) · Submission Data (Test Product Submissions) · Assessment Data (Test Compliance Assessments) · Workflow Data (Test Approval States) · Integration Data (Mock API Responses) — فئات المنصة المستقبلية (identity_access الوحدة الوحيدة الحية حالياً).

### 3) Fixtures وFactories (§10.3 — بالحرفية)

الفصل الستي (Shared Fixtures · Domain Factories · API Fixtures · Database Fixtures · Integration Fixtures · E2E Seed Data) — والحرفية الحاكمة: **"يجب تجنب Fixtures ضخمة تعتمد عليها اختبارات كثيرة بصورة تجعل فشل اختبار واحد يؤثر على اختبارات غير مرتبطة"** — والجسد الحي: **صفر ملفات Fixtures أو Factories** (لا conftest.py ولا factories/ — فحص آلي — الاختبارات الحية self-contained ببنائها داخل كل اختبار — عزل مطلق) — وFactory Boy/Faker مرشحان (بقرار ADR-111207 — §27: إنشاء Fixtures فعلية محظور) — والهيكل المقترح (backend/tests/factories + fixtures) — والحرفية: **"لا يعني ذلك إنشاء جميع المجلدات مقدماً؛ تنشأ المكونات عند وجود حاجة فعلية واعتماد نطاقها"** (§20 حرفياً).

### 4) الخصوصية (§21 و§4.2)

Personal Data: **Synthetic or approved sanitized data** — و**"يجب كذلك منع استخدام بيانات المواطنين الحقيقية في الاختبارات إلا وفق سياسة قانونية وأمنية معتمدة"** (§4.2 حرفياً) — والجسد: صفر بيانات حقيقية (حاكم بنيوياً — بلا مصادر بيانات خارجية) — وLifecycle وCleanup والReset (مواضيع المرحلة 11.1.13 القادمة — "Test Data Lifecycle · Cleanup & Reset Strategies · Privacy-Safe Test Data Governance").

## الاعتماديات

[test-isolation-policy.md](test-isolation-policy.md) — D-111208 · [../configuration/secrets-management-architecture.md](../configuration/secrets-management-architecture.md) — CFG-006 · [../../../architecture/data-integrity/delete-retention-specification.md](../../../architecture/data-integrity/delete-retention-specification.md) — DBE · قرار ADR-111207.

## معايير القبول

AC-08 (تحديد Test Data Policy) — السبعة والثمانية والستي بالحرفية والغياب المنضبط.

## المراجع

- [../workflow/logging-diagnostics-design.md](../workflow/logging-diagnostics-design.md) — LDW-008 (بلا بيانات حساسة) · [phase-readiness-report.md](phase-readiness-report.md) — Real Personal Data (§26) · قرار ADR-111207.
