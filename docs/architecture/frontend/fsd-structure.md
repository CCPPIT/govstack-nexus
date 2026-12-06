# مواصفة بنية Feature-Sliced Design (FSD Structure)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بنية Feature-Sliced Design وحدود الطبقات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-04 |
| **الخرج المرتبط** | FE-004 — Feature-Sliced Design Structure |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

اعتماد حدود طبقات FSD السبع رسمياً مع **فحص آلي إلزامي** لاتجاه الاستيراد، وحسم التعايش بين `src/app` (Next) وطبقة `pages` (FSD).

## النطاق

- **يشمل:** الطبقات، قواعد الاتجاه، الـ Public API لكل Slice، الفاحص الآلي.
- **لا يشمل:** مكونات داخلية لحزم @nexus (فحصها في WS-005).

## التفاصيل التقنية

### 1) حدود الطبقات المعتمدة (§6)

| من ↓ إلى → | app | processes | pages | widgets | features | entities | shared |
|---|---|---|---|---|---|---|---|
| **app** | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **processes** | ✗ | — | ✗ | ✓ | ✓ | ✓ | ✓ |
| **pages** | ✗ | ✗ | — | ✓ | ✓ | ✓ | ✓ |
| **widgets** | ✗ | ✗ | ✗ | — | ✓ | ✓ | ✓ |
| **features** | ✗ | ✗ | ✗ | ✗ | — | ✓ | ✓ |
| **entities** | ✗ | ✗ | ✗ | ✗ | ✗ | — | ✓ |
| **shared** | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓(داخلها) |

قواعد مضافة: يمنع Circular Dependencies بين Slices · يمنع الوصول العشوائي لملفات داخلية من Slice آخر · **Public API إلزامي لكل Slice** (index.ts/barrel).

### 2) src/app مقابل طبقة pages (حسم موثق)

`src/app` = Routing وLayouts وتكامل الـ Framework حصراً (صفحات .tsx تفوّض فوراً)؛ طبقة `pages` (FSD) = تركيب الصفحات، بباريلات `.ts` مستبعدة من التوجيه عبر `pageExtensions`، وJSX التركيب في `widgets/`. لا خلط مع Pages Router القديم إطلاقاً.

### 3) الفاحص الآلي المنفذ

`scripts/validation/validate-frontend-layers.py`: يقرأ استيرادات apps/web/src (نمط `@/layer/...` والنسبي)، يصنف كل ملف لطبقته، ويرفض أي اتجاه غير مسموح في الجدول أعلاه أو استيراداً يتجاوز الـ barrel — **بوابة CI مستقلة**. صفر مخالفات وقت الاعتماد.

## الاعتماديات

- [frontend-architecture.md](frontend-architecture.md) · [../workspace/dependency-boundaries.md](../workspace/dependency-boundaries.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-04 | مصفوفة الحدود + الفاحص الآلي الناجح |

## المراجع

1. خطة MVB-PH10.4 (§6).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
