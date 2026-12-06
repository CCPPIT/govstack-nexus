# ADR-1365: إصدار Django REST Framework (DRF Version)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1365 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§4: DRF "REST API Development" — **والقائم**: djangorestframework>=3.15,<3.17 + REST_FRAMEWORK مركزي بbase.py (IsAuthenticated افتراضياً · SessionAuthentication · NexusPagination PAGE_SIZE=20 · nexus_exception_handler · JSONRenderer حصراً) + testing.py تجاوز Throttling — و§21: Pending.

## بيان المشكلة (Problem)

أي إصدار DRF يُعتمد رسمياً وكيف تتجمد إعدادات الطبقة؟

## محددات القرار (Decision Drivers)

النطاق القائم · توافق Django 5.2 LTS · الإغلاق الافتراضي (BE-016) · §25.

## البدائل (Alternatives)

1. **قفل ==3.15 فوراً** — مرفوض جزئياً: الحسم بالتدقيق الموحد.
2. **ترقية استباقية** — مرفوض: §25 + مراجعة التوافق.
3. **تفكيك REST_FRAMEWORK لملفات** — مرفوض: المركزية قائمة ومجمدة (§25).

## القرار المقترح (Proposed Decision)

النطاق القائم (>=3.15,<3.17) أساس الاعتماد مع REST_FRAMEWORK المركزي كما هو — الحسم الرقمي بالتدقيق — أي إعداد جديد (Filtering · Versioning متقدم) بقرار عند أول حاجة فعلية — التفصيل: [BE-006](../engineering/development-environment/backend/drf-environment-specification.md).

## العواقب (Consequences)

إيجابية: طبقة API حية موحدة القاعدة (إغلاق افتراضي). سلبية: قفل رقمي معلق — Filtering بلا إعداد عام موثق (لا حاجة فعلية).

## المخاطر (Risks)

API Contract Drift (High — §24) — العقد المشترك يعالج.

## الأثر الأمني (Security Impact)

IsAuthenticated الافتراضي + Throttling + معالج استثناءات موحد — أساس أمن الطبقة.

## الأثر التشغيلي (Operational Impact)

/api/v1/ مستقر — التكامل مع الواجهة (FE-009) حي.

## الأثر على الاختبار (Testing Impact)

test_observability.py حي — تجاوز Throttling بالاختبار موثق.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-006](../engineering/development-environment/backend/drf-environment-specification.md).
