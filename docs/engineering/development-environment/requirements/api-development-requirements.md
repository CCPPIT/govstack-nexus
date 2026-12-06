# متطلبات تطوير الـAPI (API Development Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات تطوير الـAPI |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

**"توفير بيئة تسمح بتطوير واختبار التكامل بين Frontend وBackend"** (§12 حرفياً) — **"يجب أن يكون OpenAPI هو المرجع التعاقدي بين المكونات"** (حرفياً).

## النطاق

المتطلبات الثمانية بمقابلة الأدلة والفجوات — بلا نقاط نهاية أو أدوات جديدة (§26 حرفياً).

## التفاصيل التقنية

### المتطلبات الثمانية (§12 حرفياً — بالأدلة الفعلية)

| المتطلب | الدليل الفعلي / الحالة |
|---|---|
| OpenAPI Specification | **packages/api-contracts/openapi/api-v1.yaml قائم** — المرجع التعاقدي المشترك |
| API Contract Validation | **فجوة مسجلة** — فحص CI الغائب (§18) — الأداة تسبقها مراجعة واعتماد |
| Request/Response Validation | serializers بالطبقة العرضية (نمط register_user) — قائم |
| Error Response Consistency | بنية الاستثناءات المشتركة (shared/exceptions — سجلات 10.x) — قائمة |
| API Versioning | /api/v1/ مسار نسخة قائم — السياسة الموثقة تكتمل بقرار معتمد |
| Authentication Integration | رهنا مرحلة IAM المخصصة (عرف D-42: الموفر النهائي مؤجل) |
| Authorization Testing | أذونات DRF بالعرض — الصلاحيات الدقيقة بقرار معتمد |
| API Integration Testing | اختبارات وحدة/معمارية حية للنقاط القائمة — التكامل الموسع فجوة مسجلة (ADRs المعلنة) |

### قاعدة المرجع التعاقدي

العقد api-v1.yaml هو مصدر الحقيقة الوحيد للاتفاقيات بين الطرفين — "يجب تجنب تعريف واجهات API بشكل مستقل وغير متناسق بين الطرفين" (عرف DEA-008) — وأي توسعة نقاط تسبقها مراجعة عقد واعتماد.

## الاعتماديات

[معمارية تطوير API DEA-008](../api-development-architecture.md) · [ADR-11111 استراتيجية API](../../../decisions/ADR-11111-api-development-strategy.md) · [DEV-DEL-012 معمارية CI](../../devops/ci-architecture.md) (فجوتا العقد والأمن).

## معايير القبول

- **AC-10**: تحديد API Development Requirements — الثمانية أعلاه بالمرجع التعاقدي القائم.
- api-v1.yaml و/api/v1/ كما هما — صفر نقطة نهاية جديدة (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-014 متطلبات CI](ci-requirements.md) (فجوة Contract Validation).
