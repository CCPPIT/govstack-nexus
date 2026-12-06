# مواصفة حدود الاعتماديات (Dependency Boundary Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة حدود الاعتماديات بين مكونات الـ Workspace — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-05 |
| **الخرج المرتبط** | WS-005 — Dependency Boundary Specification |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

تحديد اتجاه الاعتماد المسموح بين مكونات الـ Workspace، وتفعيل **فحص آلي** لقواعد الحدود ومنع الاعتماديات الدائرية واستيراد الملفات الداخلية — بوصفها بوابة جودة إلزامية لا نصاً توجيهياً.

## النطاق

- **يشمل:** أعضاء JS/TS Workspace (apps/* وpackages/*) على مستوى package.json ومستوى الاستيراد البرمجي.
- **لا يشمل:** الـ Backend (حدودها في WS-007).

## التفاصيل التقنية

### 1) المخطط المرجعي لاتجاه الاعتماد (§7)

```
apps/web ──┬──► @nexus/ui ──────► @nexus/design-system
           ├──► @nexus/api-client ──► @nexus/shared-types
           ├──► @nexus/i18n ──► @nexus/shared-types
           ├──► @nexus/utilities ──► @nexus/shared-types
           └──► @nexus/shared-types
(رسم توضيحي للعلاقات المقترحة — وليس فرضاً بأن كل حزمة تعتمد على الأخرى)
```

### 2) قواعد الحدود السبع الإلزامية

1. التطبيقات يمكنها استهلاك Shared Packages.
2. Shared Packages **لا تعتمد على التطبيقات** إطلاقاً.
3. **يمنع Circular Dependencies** بين أي عضوين.
4. الاعتماديات معلنة بوضوح في package.json لكل عضو.
5. يمنع استيراد ملفات داخلية من Package آخر دون المرور عبر Public API.
6. لا تكرار للوظائف المشتركة في عدة حزم دون سبب موثق.
7. لا نقل Business Logic إلى Shared Packages لمجرد إعادة استخدامه.

### 3) الفحص الآلي المنفذ (بوابة الجودة)

**السكربت:** `scripts/validation/validate-workspace-boundaries.py` — يفحص فعلياً:

| الفحص | القاعدة المطبقة |
|---|---|
| سلامة العضوية | كل عضو يطابق أنماط الـ Workspace وله package.json باسم `@nexus/*` فريد |
| اتجاه الاعتماد | أي حزمة packages/* تعتمد تطبيقاً apps/* → **رفض** |
| الدوران | DFS على رسم الاعتماديات الداخلية (workspace:*) → أي Cycle يُرفض مع مسار الدورة |
| الـ Public API | كل حزمة وظيفية تعلن main/types + src/index.ts (حزم الإعدادات استثناء موثق) |
| الاستيراد العميق | مسح مصادر الحزم والتطبيق: `@nexus/x/src/...` أو هروب نسبي خارج الجذر → **رفض** |

**التسجيل في CI:** خطوة مستقلة في مهمة validate-structure (انظر .github/workflows/ci.yml) — أي PR يكسر الحدود يُرفض آلياً.

### 4) مسار التعامل مع الاستثناءات

أي استثناء لقاعدة من السبع يتطلب: تسجيله في هذه المواصفة + مراجعة معمارية موثقة + تعليق توضيحي في موقع الاستثناء — لا استثناءات صامتة.

## الاعتماديات

- [package-design-standards.md](package-design-standards.md) (قواعد Public API) · [workspace-architecture.md](workspace-architecture.md).
- [../repository/repository-standards.md](../repository/repository-standards.md) (Domain/Workspace Isolation).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-04 + AC-05 | القواعد السبع + الفحص الآلي الفعلي للاتجاه والدوران والاستيراد العميق |

## المراجع

1. خطة MVB-PH10.3 (§7، §13).
2. [../../validation/phase-10.3-validation-report.md](../../validation/phase-10.3-validation-report.md).
