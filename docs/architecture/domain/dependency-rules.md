# مواصفة قواعد الاعتماد المعمارية (Architecture Dependency Rules)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قواعد الاعتماد المعمارية وفرضها الآلي — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-15 |
| **الخرج المرتبط** | DA-015 — Architecture Dependency Rules |
| **الإصدار / الحالة** | 1.0 — Proposed (الفحص ممتد في هذه المرحلة) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد جدول §13 كقواعد مفروضة آلياً — وتمديد الفحص المعماري في هذه المرحلة: **دوران الوحدات + اتجاه النواة المشتركة**.

## النطاق

- **يشمل:** جدول القواعد، آليات الفرض، الامتدادات المنفذة.
- **لا يشمل:** Static Analysis خارجي (mypy — D-10 مؤجل).

## التفاصيل التقنية

### 1) جدول القواعد (§13) وآلية الفرض

| من | إلى | مسموح؟ | الفرض |
|---|---|---|---|
| Domain | Python Stdlib | ✅ | التزامن منفذ (النواة نقية) |
| Domain | Django / DRF / Drivers | ❌ | الفحص المزدوج (CI + pytest) |
| Application | Domain | ✅ | منفذ (register_user يستهلك المجال) |
| Application | Django HTTP | ❌ | الفحص المزدوج |
| Infrastructure | عقود Domain | ✅ | django_user_repository ينفذ العقد |
| Infrastructure | Django ORM | ✅ | موقعه الصحيح |
| Presentation | Application | ✅ | views تستدعي Handlers |
| Presentation | تفاصيل Domain الداخلية | تجنّب | عبر Handlers/DTOs حصراً (مراجعة) |
| Module A | Models الداخلية لوحدة B | ❌ | **منع كل استيراد عابر للوحدات** (أشد من الجدول — صفر تكاملات اليوم) |
| Module A | Public Contracts لوحدة B | ✅ عند التكامل | سيُفعّل بمسار واضح عند أول تكامل (DOC-04) |

### 2) الامتدادات الجديدة المنفذة في هذه المرحلة (تحديث إضافي على فاحص 10.5 — الأثر موثق في تقرير التحقق)

| الامتداد | القاعدة | الموضع |
|---|---|---|
| كشف دوران الوحدات (Import Graph + DFS) | لا دورة استيراد بين وحدات المجال | validate-backend-layers.py + test_no_circular_module_dependencies |
| اتجاه النواة المشتركة | shared/* لا تستورد modules/* إطلاقاً (الأساس لا يعتمد الأعلى) | نفس الفاحص + test_shared_kernel_does_not_depend_on_modules |

الفحص المزدوج يبقى: **بوابة CI** (validate-backend-layers.py) + **اختبارات معمارية pytest** (tests/architecture) بنفس المصفوفات الموثقة (BE-003 قاعدة عدم الازدواج المنطقي).

## الاعتماديات

- [../../backend/clean-architecture-rules.md](../../backend/clean-architecture-rules.md) — الأساس الممتد.
- [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Dependency Rules + تصميم Architecture Tests | الجدول + الامتدادان المنفذان |

## المراجع

1. خطة MVB-PH10.6 (§13، §16.4).
2. [../../../scripts/validation/validate-backend-layers.py](../../../scripts/validation/validate-backend-layers.py).
