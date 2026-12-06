# متطلبات جودة الكود (Code Quality Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات جودة الكود |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

**"فرض قواعد جودة موحدة"** (§14 حرفياً) بالبوابات التسع — **"لا يتم دمج التغييرات التي تفشل في Quality Gates الإلزامية"** (حرفياً).

## النطاق

البوابات التسع بحالتها الفعلية (حية/فجوة مسجلة) — بلا أداة جديدة (§26 حرفياً).

## التفاصيل التقنية

### البوابات التسع (§14 حرفياً — بالأدلة الفعلية)

| البوابة | الحالة الفعلية |
|---|---|
| Linting | ✓ حي — ruff (All checks passed!) + ESLint (eslint.config.mjs + packages/eslint-config) |
| Formatting | ✓ حي — ruff format --check + prettier format:check (All matched files...) |
| Type Checking | ✓ الواجهة (typecheck = turbo run typecheck) — **الخلفية فجوة مسجلة** (Type Checking Tool — قرار مفتوح) |
| Unit Testing | ✓ حي — 22 pytest + 22 vitest |
| Integration Testing | **فجوة مسجلة** — بقرار PostgreSQL بCI (TR-003) |
| Architecture Validation | ✓ حي — اختبارا المعمارية + 28 مدقق مرحلي (exit 0) |
| Dependency Scanning | **فجوة مسجلة** — الأداة تسبقها مراجعة واعتماد |
| Secret Scanning | **جزئي** — فحص صفر-أسرار آلي بالمحققين + خطافات pre-commit الأساسية — الفحص المخصص بقرار |
| Build Validation | ✓ حي — build (Compiled successfully) + Django checks بCI |

### قاعدة البوابات

البوابات الإلزامية الحية (Linting · Formatting · Unit · Architecture · Build · Typecheck-الواجهة) تحجب الدمج — والفجوات الأربع مسجلة بخارطة تعزيز معتمدة البوابة (لا عيوب فورية) — وتفاصيل الأتمتة بـ[خطة الجودة DEV-DEL-010](../../devops/code-quality-automation-plan.md).

## الاعتماديات

[خطة أتمتة الجودة DEV-DEL-010](../../devops/code-quality-automation-plan.md) · [DERA-014 CI](ci-requirements.md) · [DERA-011 الاختبار](testing-requirements.md).

## معايير القبول

- **AC-12**: تحديد Code Quality Requirements — البوابات التسع بحالتها أعلاه.
- صفر أداة جودة جديدة مثبتة (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
