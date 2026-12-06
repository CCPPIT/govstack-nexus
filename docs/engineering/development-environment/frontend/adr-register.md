# سجل قرارات الواجهة الأمامية (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات معمارية الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

خريطة القرارات العشرين المطلوبة (§20 — ADR-FE-001..020) — **"لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"** (حرفياً) — بالسلسلة الموحدة ADR-1131..1350 (docs/decisions/) بالبنية الحرفية (السياق · المشكلة · محددات · البدائل · القرار · العواقب · المخاطر + الآثار الثلاثة · الاعتماد).

## النطاق

سجل ADR-1131..1350 بحالة §20 الحرفية لكل قرار (Pending/Proposed) — ووفق عرف المستودع السجلين المتكاملين.

## التفاصيل التقنية

### جدول السجل (§20 حرفياً — بحالة كل قرار الحرفية)

| القرار | العنوان | حالة §20 الحرفية | الوثيقة التفصيلية |
|---|---|---|---|
| ADR-1131 | Node.js Version Strategy | **Pending** | [FE-002](runtime-specification.md) |
| ADR-1132 | Node Version Manager | **Pending** | [FE-002](runtime-specification.md) |
| ADR-1133 | pnpm Version Strategy | **Pending** | [FE-003](package-management-specification.md) |
| ADR-1134 | Next.js App Router | **Proposed** | [FE-004](nextjs-environment-specification.md) |
| ADR-1135 | TypeScript Strictness | **Proposed** | [FE-005](typescript-standards.md) |
| ADR-1136 | Tailwind CSS Version | **Pending** | [FE-006](styling-architecture.md) |
| ADR-1137 | Frontend Folder Architecture | **Pending** | [FE-007](workspace-structure.md) |
| ADR-1138 | Shared UI Package | **Proposed** | [FE-008](shared-packages-specification.md) |
| ADR-1139 | Design System Strategy | **Proposed** | [FE-008](shared-packages-specification.md) + [FE-006](styling-architecture.md) |
| ADR-1340 | API Client Strategy | **Pending** | [FE-009](api-client-specification.md) |
| ADR-1341 | OpenAPI Type Generation | **Pending** | [FE-009](api-client-specification.md) |
| ADR-1342 | Internationalization Library | **Pending** | [FE-010](internationalization-specification.md) |
| ADR-1343 | State Management Strategy | **Pending** | [FE-001](frontend-architecture-specification.md) (TanStack/Zustand) |
| ADR-1344 | Form Management Strategy | **Pending** | [FE-001](frontend-architecture-specification.md) (RHF/Zod) |
| ADR-1345 | Testing Framework | **Pending** | [FE-013](testing-environment-specification.md) |
| ADR-1346 | Code Quality Tooling | **Pending** | [FE-012](code-quality-specification.md) |
| ADR-1347 | Environment Variables Strategy | **Pending** | [FE-011](environment-variables-policy.md) |
| ADR-1348 | Frontend Security Strategy | **Pending** | [FE-014](frontend-security-specification.md) |
| ADR-1349 | Performance Monitoring | **Pending** | [FE-015](performance-specification.md) |
| ADR-1350 | Accessibility Standards | **Pending** | [FE-006](styling-architecture.md) (§10.3) + [FE-013](testing-environment-specification.md) |

### الملفات الفعلية (docs/decisions/)

ADR-1131-node-version-strategy · ADR-1132-node-version-manager · ADR-1133-pnpm-version-strategy · ADR-1134-nextjs-app-router · ADR-1135-typescript-strictness · ADR-1136-tailwind-css-version · ADR-1137-frontend-folder-architecture · ADR-1138-shared-ui-package · ADR-1139-design-system-strategy · ADR-1340-api-client-strategy · ADR-1341-openapi-type-generation · ADR-1342-internationalization-library · ADR-1343-state-management-strategy · ADR-1344-form-management-strategy · ADR-1345-testing-framework · ADR-1346-code-quality-tooling · ADR-1347-environment-variables-strategy · ADR-1348-frontend-security-strategy · ADR-1349-performance-monitoring · ADR-1350-accessibility-standards.

### القرارات المفتوحة المقابلة

القرارات ذات §20 "Pending" (16 قراراً) موثقة بأسئلتها المفتوحة — و"Proposed" الأربعة (App Router · Strictness · Shared UI · Design System) مقترحة-مؤسسة بالأدلة القائمة — كلها بحالة اعتماد معلقة — **"لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"**.

### التسجيل المركزي

قرار المرحلة **C-34** (معمارية الواجهة بجرد فعلي — FSD مطبَّق وبوابات سبع وTailwind v4) والمؤجل **D-47** (حدود §24 — لا إنشاء ولا تثبيت ولا تكوين) مسجلان بالـ[السجل المركزي](../../../architecture/repository/repository-decisions.md) بعد C-33/D-46.

## الاعتماديات

كل وثائق FE-001..016 · سلسلة ADR-1131..1350 · السجل المركزي.

## معايير القبول

- **AC-16**: Architectural Decisions are Recorded — الجدول العشري بحالة §20 الحرفية.
- كل قرار Proposed — لا انتقال حالة بلا بوابة معتمدة.

## المراجع

1. [فهرس قرارات البنية](../../../decisions/README.md) — السجلان المتكاملان.
2. سجل المرحلة 11.1.2 (ADR-11121..11136).
