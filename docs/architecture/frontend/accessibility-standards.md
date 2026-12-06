# مواصفة معايير الوصولية (Accessibility Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معايير الوصولية WCAG 2.2 AA — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-14 |
| **الخرج المرتبط** | FE-014 — Accessibility Standards |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد WCAG 2.2 AA كهدف تصميمي مبدئي مع متطلباته التسعة، وتحويل ما يمكن تحويله إلى فحوصات آلية منذ اليوم الأول.

## النطاق

- **يشمل:** المتطلبات التسعة، الفحوصات الآلية المتاحة، ما يبقى يدوياً.
- **لا يشمل:** اختبارات a11y آلية بالمكونات (D-12 — عند اعتماد testing-library).

## التفاصيل التقنية

### 1) المتطلبات التسعة (§17) وحالتها

| المتطلب | الحالة | الآلية |
|---|---|---|
| Keyboard Navigation | ✅ أساس | focus-visible في Primitives الجديدة؛ تدقيق كامل مع كل Component |
| Semantic HTML | ✅ | header/nav/main/footer/h1-h3 في الودجت |
| Screen Reader Support | ✅ أساس | HTML دلالي + aria-labels في Primitives |
| Accessible Forms | ✅ أساس | Label مرتبط (FE-012) |
| Sufficient Color Contrast | ✅ **آلي** | اختبار تباين WCAG رياضي في design-system (≥4.5 للنصوص) |
| Focus Management | ⏳ | مع أول Dialog (D-17 Radix) |
| Accessible Dialogs | ⏳ | مع أول Dialog (Radix = a11y مدمج) |
| Accessible Error Messages | ✅ | error/not-found localized بنص دلالي |
| Reduced Motion Support | ✅ سياسة | بلا حركات الآن؛ أي حركة مستقبلية تحترم prefers-reduced-motion (قاعدة مراجعة) |

### 2) السياسة العامة

الوصولية معيار قبول لا تحسين لاحقاً: كل Component جديد يجتاز قائمة تحقق الوصولية قبل الدمج؛ الفحص الآلي يتوسع مع اعتماد @testing-library + axe (D-12).

## الاعتماديات

- [design-system-foundation.md](design-system-foundation.md) · [form-validation.md](form-validation.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-13 | المتطلبات التسعة بحالة ودليل + الفحص الآلي المنفذ |

## المراجع

1. خطة MVB-PH10.4 (§17).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
