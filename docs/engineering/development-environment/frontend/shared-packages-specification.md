# مواصفة الحزم المشتركة (Shared Packages Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الحزم المشتركة القابلة لإعادة الاستخدام |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الحزم المشتركة (§7.3): مسؤوليات الحزم الست والمبدأ الحاكم — **"يجب منع نسخ API Types يدوياً في أكثر من مكان عندما تكون هناك آلية موثوقة لتوليدها"** (حرفياً).

## النطاق

التصميم — **بلا إنشاء UI Components أو تعديل الحزم** (§24 حرفياً) — والتسع قائمة فعلاً ومطابقة.

## التفاصيل التقنية

### مسؤوليات الحزم (§7.3 حرفياً — بالأدلة الفعلية)

| الحزمة | المسؤوليات الحرفية | الدليل الفعلي |
|---|---|---|
| packages/ui | Buttons · Inputs · Dialogs · Tables · Dropdowns · Navigation Components | @nexus/ui قائمة (مصدر TS — transpilePackages) + 7 اختبارات vitest |
| packages/design-system | Design Tokens · Typography · Colors · Spacing · Component Guidelines · Accessibility Rules | **src فعلي**: colors.ts · typography.ts · breakpoints.ts · shadows.ts · themes.ts |
| packages/shared-types | أنواع TypeScript المشتركة **اللا ترتبط بتفاصيل تنفيذ Backend** | قائمة (workspace:*) + نوع Locale المستهلك بالـmiddleware |
| packages/api-client | API Client · HTTP Configuration · Request Handling · Response Handling · Error Normalization | **src/index.ts قائم** (baseURL من NEXT_PUBLIC_API_BASE_URL ?? /api/v1 — وصول بأقواس) |
| packages/api-contracts | العقود المشتركة الناتجة عن OpenAPI | openapi/api-v1.yaml قائمة — **المولد الآلي بقرار ADR-1341** |
| packages/i18n | (التعريب — §11) | locales ar/en × navigation/common/validation + config/messages/utilities + 9 اختبارات |
| packages/utilities | الأدوات المساعدة | قائمة + 6 اختبارات |
| packages/eslint-config | قواعد ESLint المركزية | index.js قائمة (@nexus/eslint-config) |
| packages/typescript-config | إعدادات TS المركزية | base/nextjs/react-library.json (strict وnoUncheckedIndexedAccess) |

### المبدأ الحاكم للأنواع

**"يجب منع نسخ API Types يدوياً في أكثر من مكان عندما تكون هناك آلية موثوقة لتوليدها"** — والآلية الموثوقة (توليد من api-v1.yaml) **بقرار ADR-1341 معلق** — حتى حسمه: shared-types المستقلة هي المصدر — والفصل: أنواع الواجهة (عرض) ≠ أنواع العقد (بيانات Backend) — حرفياً §9.3.

### الاستهلاك الفعلي

apps/web يعتمد ست حزم workspace:* (@nexus/ui · i18n · shared-types · utilities · design-system · api-client) — الربط الصلب يمنع تكرار الإصدارات — والترجمة عبر transpilePackages (next.config.mjs القائم).

## الاعتماديات

[ADR-1138 حزمة UI المشتركة](../../../decisions/ADR-1138-shared-ui-package.md) · [ADR-1139 نظام التصميم](../../../decisions/ADR-1139-design-system-strategy.md) · [ADR-1341 توليد الأنواع](../../../decisions/ADR-1341-openapi-type-generation.md) · [FE-005 حدود الأنواع](typescript-standards.md).

## معايير القبول

- **AC-08**: Shared Packages Responsibilities are Defined — الجدول الست عشري بالأدلة أعلاه.
- الحزم التسع كما هي — صفر component جديد (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-007 هيكل مساحة العمل](workspace-structure.md).
