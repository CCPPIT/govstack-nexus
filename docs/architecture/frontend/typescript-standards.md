# مواصفة معايير TypeScript الهندسية (TypeScript Engineering Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معايير TypeScript الهندسية الصارمة — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-05 |
| **الخرج المرتبط** | FE-005 — TypeScript Engineering Standards |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

اعتماد TypeScript بصورة صارمة عبر كل حزم الواجهة: الأعلام المفعلة فعلياً، القواعد السبع، وآلية عدم تكرار تعريفات الـ API.

## النطاق

- **يشمل:** apps/web وحزم @nexus المستهلكة في الواجهة.
- **لا يشمل:** أنواع الـ Backend (تتقاطع عبر @nexus/shared-types وapi-contracts).

## التفاصيل التقنية

### 1) الأعلام الصارمة المفعلة فعلياً (typescript-config/base.json — AC-05)

`strict: true` · `noUncheckedIndexedAccess: true` · `noUnusedLocals: true` · `noUnusedParameters: true` · `noFallthroughCasesInSwitch: true` · `forceConsistentCasingInFileNames: true` · `isolatedModules: true` · `resolveJsonModule: true` — توريث موحد عبر extends في apps/web وكل حزمة.

### 2) القواعد السبعة (§7) وآلية فرضها

1. تجنب `any` — ESLint (no-explicit-any عبر eslint-config المشتركة) + المراجعة.
2. `unknown` للبيانات غير الموثوقة — إلزامي عند حدود النظام.
3. التحقق من استجابات API عند الحدود — عبر التحقق من المغلف ApiResponse قبل الاستخدام.
4. فصل Domain Types عن UI Types — الأنواع الرسمية في @nexus/shared-types؛ أنواع العرض المحلية في الطبقة.
5. **عدم تكرار تعريفات API يدوياً** — المصدر: عقود OpenAPI في @nexus/api-contracts؛ التوليد الآلي للأنواع اعتماده مستقبلاً من العقد (لا نسخ يدوي).
6. Type Inference عندما يوضح الكود — مسموح للمتغيرات المحلية، والإرجاع الصريح عند الحاجة (واجهات الحزم العامة).
7. تجنب Generics المعقدة — سقف العملي: بلا Generics شرطية متداخلة دون مراجعة.

### 3) Safe Null Handling

بفضل `strict` + `noUncheckedIndexedAccess`: كل وصول مصفوفة/سجل يعيد `| undefined` — يفرض معالجة صريحة؛ الأنماط: حراسة النوع (`isLocale`) بدل التحويلات القسرية.

### 4) تجنب Unsafe Type Assertions

`as` مسموح فقط للتحويلات الحرفية الموثقة (`as const`) — يمنع `as Unknown as T` والتحويل العابر لعدم التوافق؛ الاستثناء يمر بمراجعة موثقة.

## الاعتماديات

- [../../repository/workspace-strategy.md](../../repository/workspace-strategy.md) · [../workspace/package-design-standards.md](../workspace/package-design-standards.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-05 | الأعلام المفعلة + نجاح typecheck/build تحت strict الكامل |

## المراجع

1. خطة MVB-PH10.4 (§7).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
