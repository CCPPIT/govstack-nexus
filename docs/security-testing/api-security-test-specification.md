# مواصفات اختبار أمن واجهات API — API Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن الـAPI (D-111811 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111811 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق أمن الواجهات "أحد أهم أسطح الهجوم في GOVSTACK NEXUS" (§15) — بجرد فعلي.

## النطاق

مخاطر OWASP العشرية · فئات الاختبار الخمسية عشرية · تحقق OpenAPI السباعي.

## التفاصيل التقنية

### 1) مخاطر OWASP API Security Top 10 (§15.1 — العشرية)

Broken Object Level Authorization · Broken Authentication · Broken Object Property Level Authorization · Unrestricted Resource Consumption · Broken Function Level Authorization · Unrestricted Access to Sensitive Business Flows · Server-Side Request Forgery · Security Misconfiguration · Improper Inventory Management · Unsafe Consumption of APIs — **بنمط سلاسل الأمن السلفية (OWASP نمطاً — سلاسل RBAC والرفض — لا flip)**.

### 2) فئات الاختبار (§15.2 — API-SEC-001..015)

Authentication Validation · Authorization Validation · Object-Level Access · Tenant Isolation · Input Validation · Output Data Exposure · Rate Limiting · Request Size Limits · Error Handling · CORS Configuration · Token Validation · API Version Management · Webhook Verification · External API Trust · Sensitive Data Protection — والسيناريوهات المرتبطة (ST-001..009 — "مقترحة، وليست نتائج فعلية").

### 3) تحقق OpenAPI (§15.3 — السبعة) والجسد الحي

Security Schemes · Authentication Requirements · Request Schemas · Response Schemas · Error Responses · Endpoint Inventory · API Versioning — وSchemathesis وOWASP ZAP وPrism "بحسب نطاق الاختبارات" — **والجسد الحي**: العقود الحية فعلاً (api-v1.yaml — سلاسل العقود السلفية — نمط OpenAPI-first المجرد) وapi-standards.md السلفي (مغلف الاستجابة — نمط Error Handling) — **وصفر أدوات API-Auditing مثبتة** (§36 — فحص آلي) — وCD-009 والترقيم السلفي (0.1.0 — نمطاً).

## الاعتماديات

[../engineering/development-environment/testing/api-contract-testing-specification.md](../engineering/development-environment/testing/api-contract-testing-specification.md) — D-111405 سلفاً · [iam-security-test-specification.md](iam-security-test-specification.md) — D-111812 · قرار ADR-111809.

## معايير القبول

AC-12 (توثيق API Security Tests) — العشرية والخماسية عشرية والسبع بالجرد.

## المراجع

- [../engineering/development-environment/testing/api-contract-testing-specification.md](../engineering/development-environment/testing/api-contract-testing-specification.md) — السلف · [../../docs/api/api-standards.md](../../docs/api/api-standards.md) — المغلف السلفي · قرار ADR-111809.
