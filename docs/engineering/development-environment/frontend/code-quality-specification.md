# مواصفة جودة الكود للواجهة (Code Quality Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة جودة كود الواجهة |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الجودة (§14): الأدوات الست والبوابات الخمس — **"يجب تحديد تكلفة تشغيل كل Gate حتى لا تصبح دورة التطوير بطيئة دون داعٍ"** (حرفياً).

## النطاق

التصميم — **بلا تعديل أدوات الجودة** (§24 حرفياً) — والقائمة حية بالأدلة.

## التفاصيل التقنية

### الأدوات الست (§14 حرفياً — بالأدلة)

| الأداة | الغرض الحرفي | الدليل الفعلي |
|---|---|---|
| ESLint | Static Code Analysis | eslint.config.mjs (web) + @nexus/eslint-config المركزية + turbo lint حي |
| Prettier | Code Formatting | .prettierrc.json + format:check حي (All matched files) |
| TypeScript Compiler | Type Checking | typecheck حي (strict مركزية — FE-005) |
| EditorConfig | Editor Consistency | .editorconfig الجذري (LF · UTF-8 · مسافات) |
| Git | Version Control | الخطافات والسير الموحد |
| Git Hooks | Local Quality Checks | .pre-commit-config.yaml (prettier v3.1.0 — يستثني docs) |

### البوابات الخمس (§14 حرفياً — بالأدلة وتكلفة التشغيل)

| البوابة | الدليل الفعلي | التكلفة التشغيلية (الحرفية §14) |
|---|---|---|
| Lint | turbo run lint — حي | ثوانٍ — إلزامية محلياً وCI |
| Type Check | turbo run typecheck — حي | يعتمد ^build (زيادة مقصودة) — إلزامية CI |
| Formatting Check | format:check — حي | سريعة — خطاف + CI |
| Unit Tests | turbo run test — حي (22) | يعتمد ^build — إلزامية CI |
| Build Validation | turbo run build — حي (Compiled successfully) | الأثقل — إلزامية PR وCI |

**"يجب تحديد تكلفة تشغيل كل Gate حتى لا تصبح دورة التطوير بطيئة دون داعٍ"** — التدرج القائم: الخطافات للسريع (تنسيق) وCI للثقيل (tests/build عبر turbo cache) — والاعتماد النهائي للبوابات بقرار ADR-1346.

### الحوكمة المرتبطة

"لا يتم دمج التغييرات التي تفشل في Quality Gates الإلزامية" (عرف DERS-012) — وخطافات pre-commit وسيلة مساعدة لا بديلاً عن CI (عرف §12 المرحلة 11) — وPageExtensions والتسجيل بحكم next.config القائم.

## الاعتماديات

[ADR-1346 أدوات الجودة](../../../decisions/ADR-1346-code-quality-tooling.md) · [DERS-012 متطلبات الجودة](../requirements/code-quality-requirements.md) · [DEV-DEL-010 خطة الجودة](../../devops/code-quality-automation-plan.md).

## معايير القبول

- **AC-12**: Code Quality Strategy is Defined — الأدوات الست والبوابات الخمس بتكلفة التشغيل أعلاه.
- eslint/prettier/editorconfig/pre-commit كما هي (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-016 سير عمل المطور](frontend-developer-workflow.md).
