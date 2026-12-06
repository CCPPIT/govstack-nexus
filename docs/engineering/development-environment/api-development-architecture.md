# معمارية بيئة تطوير الـAPI (API Development Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيئة تطوير الـAPI |
| **معرف الوثيقة** | MVB-PH11.1-DEA-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توحيد طريقة التكامل بين Frontend وBackend (§11) — **"يجب تجنب تعريف واجهات API بشكل مستقل وغير متناسق بين الطرفين"** (§11 حرفياً) — بعقد موحد ومسار نسخة.

## النطاق

تدفق التكامل والمتطلبات التسعة وحالتها الفعلية — بلا نقاط نهاية جديدة (§21).

## التفاصيل التقنية

### تدفق التكامل (§11 حرفياً)

```text
Next.js Frontend → API Client → HTTP/HTTPS → Django REST Framework → Application Use Cases → Domain & Infrastructure
```

— والمطابقة الفعلية: packages/api-client (عميل الواجهة) → /api/v1/identity/ (presentation بDRF) → use cases (application) → المجال والبنية (domain/infrastructure).

### المتطلبات التسعة (§11 حرفياً — بالأدلة الفعلية)

| المتطلب | الحالة الفعلية |
|---|---|
| OpenAPI Contract | **packages/api-contracts/openapi/api-v1.yaml قائم** — عقد النص المشترك؛ أداة التوليد/التحقق الآلي غير مثبتة (drf-spectacular مرشح غير ملتزم بpyproject) |
| API Versioning Policy | **/api/v1/** مسار نسخة قائم (config/urls.py) — السياسة الموثقة تكتمل بقرار معتمد |
| Request Validation | serializers بالطبقة العرضية (نمط register_user القائم) |
| Response Schemas | عبر العقد المشترك + مخططات الاستجابة القياسية |
| Error Response Standard | بنية الاستثناءات المشتركة (shared/exceptions — سجلات 10.x) |
| Authentication Integration | JWT/المصادقة رهنا مرحلة IAM المخصصة (عرف D-42: الموفر النهائي مؤجل) |
| Authorization Checks | أذونات DRF بالطبقة العرضية — الصلاحيات الدقيقة بقرار معتمد |
| API Testing | 22 اختباراً حياً (وحدة+معمارية) — اختبارات العقد الموسعة فجوة مسجلة |
| Contract Validation | **فجوة CI مسجلة** (DEV-DEL-012: فحص عقد API من الفحوص التسعة الغائبة) |

### قاعدة التوحيد

العقد المشترك (api-v1.yaml) هو المرجع الوحيد للاتفاقيات — "API Contracts هي المرجع المشترك للاتفاقيات" (§6.3 حرفياً) — ولا تعريف متوازٍ للواجهات بين الطرفين (§11 حرفياً) — وأي توسعة نقاط نهاية تسبقه مراجعة عقد واعتماد.

## الاعتماديات

سجلات BIR-001..020 (docs/architecture/backend-integration/ — خدمة التسجيل والتكامل) · [DEV-DEL-012 معمارية CI](../devops/ci-architecture.md) (فجوتا العقد والأمن) · ADR-11111 (استراتيجية تطوير API) · ADR-0005/adr-0005 (API-First — السجل الأول).

## معايير القبول

- **AC-08**: توثيق API Development Architecture — التدفق والمتطلبات التسعة أعلاه.
- العقد النصي والمسار /api/v1/ كما هما — صفر نقطة نهاية جديدة (§21 حرفياً).

## المراجع

1. [مواصفة بيئة الخلفية](backend-environment-specification.md) — DEA-004.
2. [ADR-11111 API Development Strategy](../../decisions/ADR-11111-api-development-strategy.md).
