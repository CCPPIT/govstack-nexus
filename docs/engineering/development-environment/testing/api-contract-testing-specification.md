# مواصفة اختبار API والعقود — API & Contract Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار API والعقود (D-111206 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111206 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق اختبار واجهات API والعقود (§8) — والحرفية: **"يجب تحديد متى يكون اختبار OpenAPI كافياً ومتى نحتاج Consumer-Driven Contract Testing"** — بجرد فعلي.

## النطاق

مجالات API التسعة · الحوامات الخمسة · الأدوات · السير.

## التفاصيل التقنية

### 1) مجالات اختبار API (§8.1 — التسعة)

Request (Schema and Validation) · Response (Contract and Structure) · Authentication (Identity Verification) · Authorization (Permission Enforcement) · Errors (Consistent Error Handling) · Pagination (Correct Page Behavior) · Filtering (Correct Result Selection) · Idempotency (Safe Repeated Requests where required) · Versioning (API Compatibility) — والجسد الحي: health/live/endpoints (test_observability — حي) + إصدار /api/v1 (Versioning قائم فعلاً) — والبقية بقرارات (AuthN/AuthZ — D-111209).

### 2) أهمية Contract Testing (§8.2 — الحوامات الخمسة)

Frontend ↔ Backend (**المنفذ فعلاً** — عقود api-v1.yaml + shared-types + api-client) · Backend ↔ External Providers · Marketplace ↔ Building Block Implementations · Platform ↔ Government Systems · Service Composition ↔ Integration Adapters — **"في GOVSTACK NEXUS، هذا مهم بسبب وجود"** الحوامات الخمسة.

### 3) الأدوات المرشحة (§8.2 — الأربعة)

OpenAPI Schema Validation (**القائم فعلاً** — integrations/contracts + conformance سلفاً) · Schemathesis · Pact (**Optional**) · Prism — والحرفية: **"يجب تحديد متى يكون اختبار OpenAPI كافياً ومتى نحتاج Consumer-Driven Contract Testing"** — والقرار: ADR-111208 (OpenAPI أولاً للعقود الداخلية — Pact عند تعدد المستهلكين الحقيقيين — بقرار معتمد).

### 4) سير اختبار العقود (§8.3)

API Contract Defined → Provider Implementation + Consumer Expectations → Contract Validation → Compatible? → (Yes) Integration Approved / (No) Compatibility Failure — والجسد: العقود مصدر الحقيقة (contracts الـapi-v1.yaml السلفي — "استيراد الـ Public API الرسمي" بvitest نمطاً) — والتحقق الآلي (Schemathesis نمطاً) بقرار.

## الاعتماديات

[backend-testing-specification.md](backend-testing-specification.md) — D-111204 · [../quality/type-safety-policy.md](../quality/type-safety-policy.md) — TS strict سلفاً · قرارات ADR-111208.

## معايير القبول

AC-06 (تحديد API Testing Strategy) — التسعة بالجسد · AC-07 (تحديد Contract Testing Strategy) — الخمسة والأربعة والحرفية.

## المراجع

- [../../../../integrations/](../../../../integrations/) — العقود القائمة · [../quality/static-analysis-strategy.md](../quality/static-analysis-strategy.md) — سلف الحزم · قرار ADR-111208.
