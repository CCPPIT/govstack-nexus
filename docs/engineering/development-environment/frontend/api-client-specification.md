# مواصفة عميل الـAPI (API Client Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة عميل الـAPI وتكامل الخلفية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية عميل الـAPI (§12): **"يجب تجهيز Frontend للتكامل مع Django REST Framework Backend"** — التدفق الحرفي والمتطلبات العشرة — **"يجب ألا تعتمد واجهات المستخدم على تفاصيل Django الداخلية"** (حرفياً).

## النطاق

التصميم — **بلا تنفيذ API Integration** (§24 حرفياً محظور) — والقائم: طبقة العميل الأساسية قائمة.

## التفاصيل التقنية

### التدفق الحرفي (§12 — بالمطابقة الفعلية)

```text
Next.js Application → API Client Layer → OpenAPI Contracts → HTTP Communication → Django REST Framework → Backend Application
```

— والقائم: apps/web/src/shared/api/api-client.ts (الطبقة الأولى) → packages/api-client (baseURL من NEXT_PUBLIC_API_BASE_URL ?? /api/v1) → packages/api-contracts/openapi/api-v1.yaml (العقد) → HTTP → DRF (/api/v1/ مسار القائمة).

### المتطلبات العشرة (§12 حرفياً — بالأدلة/الحالة)

| المتطلب | الحالة الفعلية |
|---|---|
| Centralized API Configuration | ✓ قائم — baseURL مركزي بالحزمة مع افتراضي /api/v1 |
| Typed Request and Response | جزئي — TS بالحزمة؛ **التوليد من العقد بقرار ADR-1341** |
| Authentication Integration | مرشح — رهنا IAM (عرف D-42: الموفر مؤجل) |
| Error Handling | مرشح التوسعة — Error Normalization بمسؤوليات الحزمة الحرفية |
| Request Timeout Strategy | **بقرار معتمد** (قيمة افتراضية مستقبلية) |
| Retry Policy Assessment | مرشح — "Assessment" حرفياً |
| Pagination Support | عند أول قائمة فعلية |
| File Upload Support | مرشح — Safe File Upload بFE-014 |
| API Versioning Compatibility | ✓ /api/v1/ مسار نسخة قائم |
| Network Failure Handling | مرشح — مع Error Boundaries القائمة ب[locale] |

### قاعدة العزل الحاكمة

**"يجب ألا تعتمد واجهات المستخدم على تفاصيل Django الداخلية"** — والتحقق البنيوي: الواجهة تستهلك العقد (api-v1.yaml) وأنواع shared-types المستقلة حصراً — قواعد العزل الست (DEA-003 §6.3: "التواصل مع Backend يتم من خلال APIs" · "API Contracts هي المرجع المشترك") قاهرة.

## الاعتماديات

[ADR-1340 استراتيجية عميل API](../../../decisions/ADR-1340-api-client-strategy.md) · [ADR-1341 توليد الأنواع](../../../decisions/ADR-1341-openapi-type-generation.md) · [DERS-010 متطلبات API](../requirements/api-development-requirements.md) · [BIR سجلات التكامل](../../../architecture/backend-integration/).

## معايير القبول

- **AC-09**: API Integration Strategy is Documented — التدفق والمتطلبات العشرة أعلاه.
- api-client وapi-contracts كما هما — صفر نقطة نهاية أو تكامل منفذ (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-011 متغيرات البيئة](environment-variables-policy.md) (NEXT_PUBLIC_API_BASE_URL).
