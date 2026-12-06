# مواصفة أساس الـ API (API Foundation Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أساس الـ API الموحد — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-06 |
| **الخرج المرتبط** | BE-006 — API Foundation Specification |
| **الإصدار / الحالة** | 1.0 — Proposed (الأساس منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

توثيق أساس API موحد قابل للتطور وفق مبادئ §9 التسعة — **دون تنفيذ أي Endpoint أعمال فعلي في هذه المرحلة** (نقطة التسجيل المرجعية لـ identity_access سبقت هذه المرحلة كقالب، والنقطة الوحيدة المضافة هنا هي فحص الصحة التشغيلي DOC-13).

## النطاق

- **يشمل:** المغلف، الإصدارات، الترقيم، الفلترة، الأخطاء، المعدل، العقود.
- **لا يشمل:** نقاط أعمال جديدة (10.6+).

## التفاصيل التقنية

### 1) مبادئ §9 — الحالة المنفذة

| المبدأ | التنفيذ |
|---|---|
| REST API | DRF بجسم JSON حصراً (JSONRenderer فقط) |
| OpenAPI Specification | المصدر المرجعي: packages/api-contracts/openapi/api-v1.yaml — التوليد الآلي للعملاء مستقبلاً |
| Consistent Response Structure | المغلف {success,data,message,error} من shared/api/responses — مطابق للعقد |
| Standard Error Format | error{code,message,details} + معالج موحد (DOC-08) |
| Request Validation | Serializers في طبقة Presentation + تحقق Domain مستقل (لا يغني أحدهما عن الآخر) |
| Pagination Strategy | NexusPagination: page/page_size بحد أقصى 100 — ضمن المغلف |
| Filtering and Sorting Strategy | سياسة موحدة: معاملات query قياسية لكل قائمة (filter=, sort=) — تُطبق عند أول قائمة فعلية مع توثيقها في العقد |
| API Versioning | بادئة /api/v1/ في urls الجذرية — إصدار جديد = بادئة موازية مع فترة انتقالية موثقة |
| Authentication/Authorization Integration | الافتراضي إغلاق (IsAuthenticated) + Session حالياً؛ JWT يُعتمد مع مرحلة الهوية (D-18 موثق في 10.4) |
| Rate Limiting Strategy | DRF Throttling مفعّل مبدئياً في الأساس، يُعطل في testing؛ السياسة الرقمية تُحدد مع مرحلة الأمن |

### 2) المسار والعقد المرجعي

`/api/v1/` — مثال §9 التوضيحي `GET /api/v1/building-blocks` **مستقبلي فقط**؛ لا تنفذ هنا (§9 صريح).

### 3) قاعدة العقد

أي Endpoint مستقبلي يبدأ بعقده في api-contracts ثم التنفيذ المطابق — API-First فعلياً لا اسمياً (المبدأ §2 السابع).

## الاعتماديات

- [error-handling.md](error-handling.md) · [../../api/api-standards.md](../../api/api-standards.md).
- [../../../packages/api-contracts/openapi/api-v1.yaml](../../../packages/api-contracts/openapi/api-v1.yaml) — العقد المرجعي.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد API Foundation Strategy | مبادئ §9 التسعة بحالتها المنفذة |

## المراجع

1. خطة MVB-PH10.5 (§9).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
