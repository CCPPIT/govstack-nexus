# مواصفة استراتيجية اختبار الـ Workspace (Workspace Testing Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة استراتيجية اختبار الـ Workspace — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-09 |
| **الخرج المرتبط** | WS-009 — Workspace Testing Strategy |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

جعل كل حزمة **قابلة للاختبار بصورة ملائمة لمسؤوليتها** عبر سبعة أنواع اختبار معرفة، مع تنفيذ فعلي للنوعين المتاحين الآن وتوثيق القيود والمؤجل — بشرط صريح: لا يكفي اختبار واجهة المستخدم وحده للتحقق من صحة المعمارية.

## النطاق

- **يشمل:** حزم JS/TS والـ Backend والاختبارات العابرة للحدود.
- **لا يشمل:** اختبارات المنتج الوظيفية (10.4+).

## التفاصيل التقنية

### 1) الأنواع السبعة — الحالة الفعلية

| نوع الاختبار | النطاق | التنفيذ الحالي | الأداة |
|---|---|---|---|
| Unit Tests | وظائف ومكونات منفردة | ✅ Backend: 11 اختبار (domain/application) · ✅ **حزم JS: utilities (4) + i18n (3)** — منفذة في هذه المرحلة | pytest · **vitest** |
| Integration Tests | التفاعل بين الحزم | ⏳ مؤجل (يتطلب أول تكامل فعلي بين حزمتين) | vitest |
| Type Tests | التحقق من TypeScript Contracts | ✅ `typecheck` (tsc --noEmit) عبر Turborepo | tsc |
| Build Tests | التحقق من نجاح البناء | ✅ `next build` + `ruff format --check` + فحص JSON/YAML/TOML | turbo |
| Dependency Tests | التحقق من حدود الاعتماد | ✅ **validate-workspace-boundaries.py** — منفذ في هذه المرحلة (اتجاه/دوران/استيراد عميق/Public API) | Python script |
| Accessibility Tests | سهولة الوصول للمكونات | ⏳ مؤجل — قرار D-12 | @testing-library + axe (بانتظار سجل اعتماد) |
| E2E (تكاملية عبر الأنظمة) | مسارات مستخدم كاملة | ⏳ مؤجل إلى مرحلة الاختبارات العليا | Playwright (D-12) |

### 2) قرارات التنفيذ في هذه المرحلة (سجل اعتماد vitest — §4.4 من سياسة الاعتماديات)

```
Dependency Name:       vitest
Version:               ^3.0.0 (devDependency في الجذر — أداة مشتركة)
Purpose:               اختبارات وحدة لحزم JS/TS (توحيد العدّاء بين الحزم)
Used By:               @nexus/utilities · @nexus/i18n (وسيتوسع مع الحزم)
Alternative Solutions: jest (أثقل إعداداً للـ ESM/TS) · node:test (أقل نضجاً للـ TS)
Security Status:       لا ثغرات معروفة وقت الاعتماد
Maintenance Status:    نشط جداً (فريق VoidZero/Vite)
Approval Status:       أُضيف وفق تسليم 10.3 — بانتظار الاعتماد الرسمي للمرحلة
```

**تنفيذ الاختبارات:** `packages/utilities/tests/*.test.ts` (cn · isRtlLocale · slugify · formatDate) و`packages/i18n/tests/*.test.ts` (القواميس · الاتجاهات) — التشغيل عبر `pnpm test` (turbo run test) الذي ينفذ في الحزم التي تعرف المهمة فقط (قاعدة WS-008 الرابعة).

### 3) قاعدة المعمارية الصريحة (§11)

**لا يكفي اختبار واجهة المستخدم فقط للتحقق من صحة المعمارية** — لذا فحص الحدود (Dependency Tests) وفحص الأنواع (Type Tests) وفحص البنية (validate-structure) اختبارات معمارية إلزامية موازية لاختبارات الوحدات.

## الاعتماديات

- [build-orchestration.md](build-orchestration.md) (تشغيل test عبر turbo) · [dependency-boundaries.md](dependency-boundaries.md).
- [../repository/dependency-policy.md](../repository/dependency-policy.md) — سجل vitest والمؤجل.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-09 | سبعة أنواع بحالة صريحة + تنفيذ فعلي (vitest + فحص الحدود) + المؤجل الموثق |

## المراجع

1. خطة MVB-PH10.3 (§11).
2. [../../testing/testing-strategy.md](../../testing/testing-strategy.md) — الهرم العام.
