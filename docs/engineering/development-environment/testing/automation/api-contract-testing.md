# مواصفة اختبار العقود — API Contract Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار العقود (D-111405 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111405 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق التحقق من توافق أطراف الـAPI (§7) — **"يجب أن تكون عقود API واضحة وقابلة للتحقق، حتى لا يؤدي تعديل Backend إلى كسر Frontend أو التكاملات الخارجية"** — بجرد فعلي.

## النطاق

المعمارية · الأدوات الأربعة · المتطلبات العشرة · قاعدة الأثر.

## التفاصيل التقنية

### 1) معمارية التحقق (§7.2) والأدوات (§7.3 — الأربعة)

API Contract (OpenAPI) → Frontend API Client ‖ Backend API Provider → Contract Validation → Compatibility Results — والأدوات: OpenAPI Validator · Schemathesis · Pact · Prism — **نمط قرار العقود السلفي حرفياً (OpenAPI-أولاً — Pact عند تعدد المستهلكين — ADR-111208 سلفاً — لا تعارض AC مستمر)**.

### 2) متطلبات التحقق (§7.4 — العشرة)

Validate OpenAPI Specification · Request Schemas · Response Schemas · Required Fields · Error Responses · Detect Breaking Changes · API Version Compatibility · Authentication Requirements · Pagination Contracts · Content Types — والجسد: العقود الحية (integrations/govstack/contracts — api-v1.yaml) مصدرها — وtests/contract README placeholder (بلا اختبارات — فحص آلي).

### 3) قاعدة الأثر الحاكمة (§7.5) والمثال

مثال الفصل (name → displayName) تعليمي — **والحرفية الحاكمة: "لا يُسمح باعتبار تغيير العقد آمناً دون تحليل أثره على المستهلكين"** — متسقة مع سلاسل العقود والConformance السلفية — والكسر يُكتشف آلياً (Detect Breaking Changes — المتطلب 6) عند تفعيل الأداة بقرارها.

## الاعتماديات

[api-contract-testing-specification.md](../api-contract-testing-specification.md) — D-111206 السلفي · [../../../../../integrations/govstack/contracts/](../../../../../integrations/govstack/contracts/) — العقود الحية · قرار ADR-111405.

## معايير القبول

AC-05 (تحديد API Contract Testing) — المعمارية والأربعة والعشرة وقاعدة الأثر.

## المراجع

- [../automation/../integration/mock-api-specification.md](../integration/mock-api-specification.md) — Prism نمطاً · [unified-test-execution.md](unified-test-execution.md) — API Runner · قرار ADR-111405.
