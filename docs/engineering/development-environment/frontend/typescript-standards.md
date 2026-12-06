# معايير TypeScript (TypeScript Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معايير TypeScript وحدود الأنواع |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية TypeScript (§9): المبادئ الثمانية وإعدادات §9.2 وحدود الأنواع الخمس — **"يتم اعتماد الإعدادات بعد اختبار توافقها مع جميع التطبيقات والحزم"** (حرفياً) — والقائم: إعدادات مركزية منفذة فعلاً.

## النطاق

التصميم — **بلا تعديل tsconfig** (§24 حرفياً) — والقائم يوثق كما هو.

## التفاصيل التقنية

### المبادئ الثمانية (§9.1 حرفياً — بالأدلة)

| المبدأ | الدليل الفعلي |
|---|---|
| Strict Type Checking | **strict: true** بpackages/typescript-config/base.json (مركزية) |
| Explicit Types | أنواع صريحة بمصادر الحزم |
| Reusable Interfaces | @nexus/shared-types (أنواع مشتركة مركزية) |
| Type-Safe API Integration | api-client بTS + نوع Locale من shared-types (middleware) |
| Avoid Any | الوضع الصارم يمنع الضمني |
| Runtime Validation | **مرشح** — Zod غير مثبت (ADR-1131 قرارات الواجهة) |
| Consistent Naming | forceConsistentCasingInFileNames: true |
| Centralized Shared Types | packages/shared-types قائمة (workspace:*) |

### إعدادات §9.2 (المقابلة الفعلية — مركزية بالميراث)

| الإعداد | الحالة الفعلية |
|---|---|
| strict | ✓ true (base.json مركزي) — يضم noImplicitAny وstrictNullChecks ضمناً |
| noImplicitAny | ✓ ضمن strict |
| strictNullChecks | ✓ ضمن strict |
| noUncheckedIndexedAccess | ✓ true (base.json) |
| noFallthroughCasesInSwitch | ✓ true (base.json) |
| forceConsistentCasingInFileNames | ✓ true (base.json) |
| — وملاحظة مركزية: apps/web/tsconfig.json يرث nextjs.json | **Centralize Shared Configuration (§19) منفذة** |
| — إعداد محلي إضافي قائم | noPropertyAccessFromIndexSignature: true (web — واجب الوصول بأقواس: process.env["..."] بالعميل القائم) |

**"يتم اعتماد الإعدادات بعد اختبار توافقها مع جميع التطبيقات والحزم"** — والتحقق الحي: typecheck يمر بكل التطبيقات والحزم التسع (turbo run typecheck) — التوافق مثبت فعلياً بإعداداتها القائمة.

### حدود الأنواع الخمسة (§9.3 حرفياً — بالخريطة الفعلية)

| حد النوع | المسكن الفعلي |
|---|---|
| Domain Types | packages/shared-types (المشتركة المستقلة عن Backend) |
| API Contract Types | packages/api-contracts (العقد) + المولد المستقبلي (ADR-1341 — "يجب منع نسخ API Types يدوياً" عرف FE-008) |
| UI Types | packages/ui + @nexus/design-system |
| Form Types | مرشحة — React Hook Form غير مثبت (ADR-1344) |
| Infrastructure Types | packages/typescript-config (بنية التكوين) + types/global.d.ts (apps/web) |

**"لا ينبغي الخلط بين نموذج البيانات القادم من Backend ونموذج العرض المستخدم داخل واجهة المستخدم"** — والفصل البنيوي القائم: shared-types مستقلة عن تفاصيل Backend حرفياً (FE-008).

## الاعتماديات

[ADR-1135 صرامة TypeScript](../../../decisions/ADR-1135-typescript-strictness.md) · [packages/typescript-config](../../../../packages/typescript-config/) · [FE-012 الجودة](code-quality-specification.md) (Type Check gate).

## معايير القبول

- **AC-05**: TypeScript Standards are Defined — المبادئ والإعدادات والحدود الخمسية أعلاه.
- tsconfig ×3 وtypescript-config كما هي (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-008 الحزم المشتركة](shared-packages-specification.md).
