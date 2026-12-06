# مواصفة قواعد Clean Architecture (Clean Architecture Rules)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة قواعد Clean Architecture وفرضها الآلي — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-03 |
| **الخرج المرتبط** | BE-003 — Clean Architecture Rules |
| **الإصدار / الحالة** | 1.0 — Proposed (الفرض الآلي منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

تثبيت قواعد اعتماد الطبقات الست **كبوابة آلية إلزامية** لا توصية نصية: القاعدة تنحرف = الاختبارات تفشل وCI يرفض.

## النطاق

- **يشمل:** القواعد الست، آلية الفحص المزدوجة (سكربت CI + اختبارات pytest)، مسار الاستثناءات.
- **لا يشمل:** معايير بناء الوحدة (DOC-04).

## التفاصيل التقنية

### 1) القواعد الست المعتمدة (§4.3)

| # | القاعدة | التنفيذ المرجعي |
|---|---|---|
| 1 | Domain لا يستورد django / rest_framework / celery / psycopg إطلاقاً | entities/user.py نقية (dataclasses + Enums) |
| 2 | Application تعتمد Domain وعقوده فقط (لا Django/DRF/Celery) | commands/register_user.py يستهلك domain حصراً |
| 3 | Infrastructure تنفذ واجهات Domain (عكسي الاعتماد) | django_user_repository ينفذ UserRepository |
| 4 | Presentation تستقبل HTTP وتحوّل لأوامر/استعلامات | views.py رقيقة تفوض Commands |
| 5 | لا Business Logic أساسية في Views/Serializers | القواعد في domain/services |
| 6 | الاتجاه نحو الطبقات الداخلية حصراً | الفاحص يرفض أي اتجاه معاكس |

### 2) الفحص المزدوج المنفذ (متطلب §15 الصريح: منع اعتماد Domain على Django غير المقصود)

| الآلية | الموضع | دورة التشغيل |
|---|---|---|
| **اختبارات معمارية pytest** | apps/backend/tests/architecture/test_layer_boundaries.py | مع كل `pytest` (فرض محلي فوري للمطور) |
| **سكربت بوابة CI** | scripts/validation/validate-backend-layers.py | خط validate-structure في GitHub Actions |

كلاهما يحلل AST لكل ملفات modules/ ويطبق نفس مصفوفة القواعد (وحدها المصدر — لا ازدواج منطق: السكربت والاختبار يقرآن نفس قوائم الممنوعات المعرّفة محلياً بشكل مطابق وموثق).

### 3) الوحدات عبر الحدود

قاعدة إضافية مفروضة آلياً: وحدة Domain لا تستورد داخل وحدة أخرى (`modules/a` ↛ `modules/b`) — التعاون عبر shared kernel أو العقود؛ التعريب المستقبلي للتكامل عبر Application Layer.

### 4) مسار الاستثناءات

أي استثناء لقاعدة يتطلب: مراجعة معمارية موثقة + سطر في هذه المواصفة + تعليق توضيحي في موقع الاستثناء — لا استثناءات صامتة (نمط WS-005).

## الاعتماديات

- [backend-architecture.md](backend-architecture.md) · [testing-strategy.md](testing-strategy.md).
- [../../workspace/dependency-boundaries.md](../../workspace/dependency-boundaries.md) — النمط المعمول به في JS/TS.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد قواعد Clean Architecture + مراجعة التوافق | القواعد الست + الفحص المزدوج الناجح |

## المراجع

1. خطة MVB-PH10.5 (§4.3، §15، §22).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
