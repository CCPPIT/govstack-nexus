# سير عمل مطور الواجهة (Frontend Developer Workflow)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة سير عمل مطور الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

سير العمل (§16): التدفق الحرفي الاتناعشر — **"يجب توثيق الأوامر الفعلية بعد اعتماد الأدوات والإصدارات"** (حرفياً) — والأوامر أدناه **من المصادر الحية** (package.json/Makefile) حصراً — عرف "لا نفترض أن جميع الأوامر موجودة".

## النطاق

التصميم — **بلا أوامر جديدة ولا سكربتات** (§24 حرفياً) — ويتكامل مع سير العمل العام (DEA-010 بخطوته الخمس عشرة).

## التفاصيل التقنية

### التدفق الحرفي الاتناعشر (§16 — بمقابلة الأوامر الحية)

| # | الخطوة الحرفية | الأمر الفعلي (المصدر الحي) |
|---|---|---|
| 1 | Open Repository | clone + فتح apps/web بVS Code |
| 2 | Load Frontend Workspace | pnpm install (جذر Monorepo — Makefile install) |
| 3 | Validate Runtime | node -v (≥20.11) · pnpm -v (9.15.9) — setup-dev.ps1 يفحصها |
| 4 | Install Dependencies | pnpm install (workspace كامل) |
| 5 | Run Development Server | pnpm run dev (turbo run dev) — apps/web على منفذ Next |
| 6 | Develop Feature | طبقات FSD (widgets/shared/features — FE-007) |
| 7 | Run Lint and Type Check | pnpm run lint + pnpm run typecheck |
| 8 | Run Tests | pnpm run test (vitest — 22 حية) |
| 9 | Build Validation | pnpm run build (turbo) |
| 10 | Code Review | PR إلى main/develop + المراجعة |
| 11 | Commit Changes | Conventional Commits + خطافات pre-commit |
| 12 | (CI Validation ضمن السير العام) | ci.yml job frontend (lint/typecheck/test/build حية) |

### قواعد السير

1. الأوامر من package.json وMakefile حصراً — بلا اختراع — وبديل dev-commands.ps1 لWindows (ROOT-011).
2. بوابات متدرجة (lint/typecheck قبل tests قبل build) — تكلفة التشغيل بالتدرج (FE-012 حرفياً).
3. turbo cache يسرّع الأعواد — Developer Experience (§3: Developer-Friendly).

## الاعتماديات

[FE-012 الجودة](code-quality-specification.md) · [DEA-010 السير العام](../developer-workflow.md) · [ADR-1346 أدوات الجودة](../../../decisions/ADR-1346-code-quality-tooling.md).

## معايير القبول

- ضمن AC-01..20: تغطية Build and Development Workflow وDeveloper Experience وFrontend Environment Validation (§3) بهذا التدفق وببوابات FE-012 — التحقق الآلي بالمحقق (Frontend Environment Validation حي: 22 اختباراً + build).
- صفر سكربت جديد (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [Makefile ROOT-011](../../../../Makefile) — الواجهة الموحدة.
