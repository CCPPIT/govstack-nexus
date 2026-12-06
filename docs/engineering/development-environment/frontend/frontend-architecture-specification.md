# مواصفة معمارية بيئة الواجهة الأمامية — الوثيقة الأم (Frontend Architecture Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية بيئة الواجهة الأمامية — الوثيقة الأم |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

الهدف الحرفي §2: **"تحديد البيئة الهندسية التي سيعمل ضمنها فريق تطوير الواجهة الأمامية"** بصفاتها التسع: Maintainable · Scalable · Secure · Reproducible · Testable · Developer-Friendly · Compatible with the Monorepo Architecture · Ready for API Integration · Suitable for Enterprise Applications — **"لا تهدف هذه المرحلة إلى بناء واجهات المستخدم أو تنفيذ خصائص المنصة، وإنما إلى تصميم البنية التقنية لبيئة تطوير Frontend"** (حرفياً).

## النطاق

مجالات هندسة الواجهة الثمانية عشر (§3) بخريطة تغطية وثائق FE-001..018 — والقائم الفعلي **أغنى من المقترض**: FSD مطبَّق فعلاً ببوابات سبع وmiddleware لغوي حي وTailwind v4 بtokens مركزية.

## التفاصيل التقنية

### خريطة تغطية المجالات (§3) — إلى وثائق المرحلة

| المجال الحرفي | تغطيته |
|---|---|
| Frontend Runtime Architecture · Node.js Environment | [FE-002](runtime-specification.md) |
| Package Manager Architecture | [FE-003](package-management-specification.md) |
| Next.js Development Environment · React Environment | [FE-004](nextjs-environment-specification.md) |
| TypeScript Configuration | [FE-005](typescript-standards.md) |
| Tailwind CSS Environment | [FE-006](styling-architecture.md) |
| Frontend Workspace Architecture · Shared Packages Architecture | [FE-007](workspace-structure.md) + [FE-008](shared-packages-specification.md) |
| API Client Environment | [FE-009](api-client-specification.md) |
| Internationalization Environment | [FE-010](internationalization-specification.md) |
| Environment Variables | [FE-011](environment-variables-policy.md) |
| Code Quality Tools · Frontend Testing Environment | [FE-012](code-quality-specification.md) + [FE-013](testing-environment-specification.md) |
| Frontend Security | [FE-014](frontend-security-specification.md) |
| Build and Development Workflow · Developer Experience · Frontend Environment Validation | [FE-016](frontend-developer-workflow.md) |
| Performance · Configuration Governance · ADRs | [FE-015](performance-specification.md) + [FE-017](adr-register.md) + [FE-018](frontend-readiness-report.md) |

### المكدس التقني المقترح (§4 حرفياً — أربعة عشر طبقة بالأدلة الفعلية)

| الطبقة | التقنية | الدليل الفعلي / الحالة |
|---|---|---|
| Runtime | Node.js | engines ≥20.11 — CI node 20 |
| Framework | Next.js | ^15.1 — apps/web قائم |
| UI Library | React | ^19 — قائم |
| Language | TypeScript | ^5.7 — strict مركزية |
| Package Manager | pnpm | 9.15.9 packageManager |
| Monorepo | Turborepo | ^2.3.3 — turbo.json |
| Styling | Tailwind CSS | **v4 CSS-first** (@tailwindcss/postcss قائم) |
| UI Components | Shared UI Package | @nexus/ui قائمة (workspace:*) |
| Validation | Zod | **مرشح غير مثبت** (قرار ADR-1131) |
| Forms | React Hook Form | **مرشح غير مثبت** |
| Server State | TanStack Query | **مرشح غير مثبت** |
| Client State | Zustand | **مرشح غير مثبت** |
| Internationalization | i18next Ecosystem | **بنية i18n قائمة** (packages/i18n بlocales ar/en ×3 namespaces) — مكتبة العرض النهائية قرار |
| Testing | Vitest / Playwright | vitest قائم (22 اختباراً) — Playwright مرشح |
| Linting · Formatting | ESLint · Prettier | قائمان حيان |
| API Contracts | OpenAPI | packages/api-contracts/openapi/api-v1.yaml قائمة |

**"ملاحظة: هذه قائمة تقنية مقترحة وليست قراراً نهائياً معتمداً. يجب التحقق من توافق إصدارات الأدوات وإمكانية دمجها قبل التنفيذ"** (حرفياً) — والمثبت منها قائم فعلاً بقيوده المعلنة، والمرشح (Zod · RHF · TanStack · Zustand · Playwright) ليس بpackage.json ولا يضاف هنا (§24).

### الأدلة الفعلية الكبرى (Repository Inspection)

1. **Feature-Sliced Design مطبَّق فعلاً** بapps/web/src (app/[locale] · features · entities · widgets ×5 · shared · processes · pages · styles · types — 26 ملفاً) — موثق بسجلات سابقة (docs/architecture/frontend/fsd-structure.md).
2. **بوابات سبع فعلياً** بحزم app/[locale]: (public) · (government) · (provider) · (architect) · (admin) · (governance) — تطبيق واحد متعدد البوابات (REP-002).
3. **middleware لغوي حي** (src/middleware.ts): كشف اللغة كوكي→ترويسة→الافتراضي العربي وتحويل المسارات إلى /{locale}/... عبر @nexus/i18n (DEFAULT_LOCALE · SUPPORTED_LOCALES).
4. **Tailwind v4 CSS-first** (postcss.config.mjs): @import "tailwindcss" + @source لمصادر @nexus/ui + **@theme برموز مطابقة حرفياً لـ@nexus/design-system** (colors/breakpoints/shadows/typography/themes قائمة بالحزمة).
5. **رؤوس أمنية قائمة** بnext.config.mjs: nosniff · X-Frame SAMEORIGIN · Referrer-Policy · Permissions-Policy · **CSP Report-Only** ("الهدف Strict بـnonce عند النشر").
6. **tsconfig مركزي**: apps/web/tsconfig.json يرث packages/typescript-config/nextjs.json (strict + noUncheckedIndexedAccess + noFallthroughCasesInSwitch + forceConsistentCasingInFileNames) + noPropertyAccessFromIndexSignature محلياً — **Centralize Shared Configuration (§19) منفذة**.

## الاعتماديات

[معمارية البيئة DEA-001](../development-environment-architecture.md) · [المحطة WSA-001](../workstation/workstation-architecture-specification.md) · سلسلة ADR-1131..1350 ([سجل FE-017](adr-register.md)) · سجلات الواجهة القديمة (docs/architecture/frontend/ — fsd-structure · frontend-security).

## معايير القبول

- **AC-01**: Frontend Scope is Defined — خريطة §3 أعلاه والصفات التسع.
- **AC-18**: Implementation Scope is Clearly Bounded — §24 حرفياً (المحظور أربعة عشر).

## المراجع

1. [سجل القرارات FE-017](adr-register.md) — ADR-1131..1350.
2. [تقرير الجاهزية FE-018](frontend-readiness-report.md) — بوابة §25.
