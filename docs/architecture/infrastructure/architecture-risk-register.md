# سجل المخاطر المعمارية (Architecture Risk Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل مخاطر معمارية البنية التحتية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-14 |
| **الخرج المرتبط** | ARD-014 — Architecture Risk Register |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق المخاطر التسعة (§17) مع التأثير والتخفيف **والحالة الفعلية للتخفيف في المستودع** — سجل حي يُحدَّث مع كل subphase من 10.7.

## النطاق

- **يشمل:** المخاطر التسعة بحالة التخفيف القائمة.
- **لا يشمل:** مخاطر الأعمال/التشغيل الإنتاجي (خارج نطاق البنية التحتية).

## التفاصيل التقنية

### 1) سجل المخاطر التسعة — بالتخفيف الفعلي

| # | الخطر | التأثير | التخفيف المعتمد | حالة التخفيف في المستودع |
|---|---|---|---|---|
| R-01 | ORM Leakage | Domain Coupling | Architecture Tests | ✅ مفعّل — الفحص المزدوج يمنع django/psycopg في Domain |
| R-02 | Cross-Module Data Access | Boundary Violation | Module Contracts | ✅ منع كل استيراد عابر للوحدات (10.6) |
| R-03 | Oversized Aggregates | أداء وتعقيد | Aggregate Review | ✅ قواعد DOC-07 (قاعدة 4: حجم = الاتساق) |
| R-04 | Generic Repositories | تجريد زائد | Selective Repository | ✅ قرار ADR-1071-005 + DOC-12 |
| R-05 | Long Transactions | Lock Contention | Explicit Boundaries | ✅ ADR-1071-007 (قاعدة 1: لا خارجي داخل معاملة) |
| R-06 | Unsafe Migrations | فقدان بيانات | Migration Review | ✅ حوكمة DOC-11 — وتقييد هذه المرحلة بلا Migrations |
| R-07 | Premature Microservices | تعقيد تشغيلي | Modular Monolith | ✅ ADR-0002 + قرار البنية الواحدة |
| R-08 | Excessive Caching | عدم اتساق | Measured Caching | ✅ قاعدة القياس قبل التحسين (DOC-10) — قرار Cache مؤجل |
| R-09 | Direct External Calls | مشاكل موثوقية | Infrastructure Adapters | ✅ ADR-1071-011 — Ports حصراً |

### 2) سياسة السجل

كل subphase قادم (10.7.2+) تُحدّث حالة المخاطر المتعلقة بها؛ خطر بحالة "غير مخفف" يمنع اعتماد المرحلة الممتدة له — لا مخاطر صامتة.

## الاعتماديات

- [infrastructure-architecture-review.md](infrastructure-architecture-review.md) — الخلاصات المرجعية.
- [migration-governance.md](migration-governance.md) · [external-adapter-architecture.md](external-adapter-architecture.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| إنشاء Architecture Risk Register | المخاطر التسعة بالتأثير والتخفيف والحالة |

## المراجع

1. خطة MVB-PH10.7.1 (§17).
2. [../../validation/phase-10.7.1-validation-report.md](../../validation/phase-10.7.1-validation-report.md).
