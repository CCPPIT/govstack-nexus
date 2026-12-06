# مواصفة بيئة Django REST Framework — DRF Environment Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة DRF (BE-006 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق بيئة طبقة الـAPI (§9) — DRF مسؤول "تقديم REST APIs للـ Frontend والتكاملات الخارجية" — دون إنشاء Endpoints جديدة (§25).

## النطاق

مسؤوليات الطبقة §9.2 الأحد عشر + المعمارية §9.3 — بجرد فعلي لإعدادات REST_FRAMEWORK والعقد.

## التفاصيل التقنية

### 1) مسؤوليات الطبقة الأحد عشر (§9.2) — الدليل الفعلي

| المسؤولية | الدليل الفعلي |
|---|---|
| Serializers | presentation/api/serializers.py بidentity_access |
| API Views | presentation/api/views.py |
| URL Routing | config/urls.py: /api/v1/identity/ (بادئة الإصدار) + presentation/api/urls.py |
| Authentication | SessionAuthentication افتراضياً (JWT بمرحلة IAM) |
| Permissions | DEFAULT_PERMISSION_CLASSES = IsAuthenticated — **الإغلاق الافتراضي**؛ العامة تعلن AllowAny صراحة |
| Pagination | NexusPagination الموحد من shared + PAGE_SIZE=20 |
| Filtering | مستقبلاً بكل endpoint — لا إعداد عام قائم (موثق) |
| Throttling | مفعّل بالإنتاج/التطوير — يُعطَّل بtesting.py (DEFAULT_THROTTLE_CLASSES=[]) |
| API Versioning | بادئة المسار /api/v1/ (الإصدار الأول) |
| Exception Handling | nexus_exception_handler الموحد (يفك شجرة الاستثناءات للمغلف القياسي) |
| Response Serialization | JSONRenderer حصراً — "الـ API لا يقدم صفحات مستعرض" |

### 2) المعمارية (§9.3) — التدفق الحرفي مطبَّق فعلياً

Frontend → HTTP Request → Django Middleware (CorrelationId) → DRF API Endpoint → Serializer/Validation → Application Use Case (commands/queries) → Domain Logic → Repository Interface (domain/repositories) → Persistence Implementation (infrastructure/persistence) → PostgreSQL.

**"يجب أن تظل API Layer رقيقة، وأن يتم تنفيذ Business Rules في Domain/Application Layers"** (§9.3 حرفياً) — مثبت آلياً بفاحص الطبقات (validate-backend-layers.py exit 0) وtest_layer_boundaries.py.

### 3) العقد المشترك

packages/api-contracts/openapi/api-v1.yaml — عقد REST المشترك مع الواجهة (FE-009 — عميل /api/v1) — استراتيجية التوثيق: ADR-1369 (Pending).

## الاعتماديات

[django-environment-specification.md](django-environment-specification.md) · api-v1.yaml · قراري ADR-1365/1369 · FE-009 (التكامل).

## معايير القبول

AC-07 (معمارية DRF موثقة) — الأحد عشر + التدفق + الإغلاق الافتراضي بجرد فعلي.

## المراجع

- [backend-security-specification.md](backend-security-specification.md) — BE-016 (المبدأ الحاكم).
- [../api-development-architecture.md](../api-development-architecture.md) — معمارية الـAPI الأم.
