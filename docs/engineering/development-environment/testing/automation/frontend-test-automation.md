# مواصفة أتمتة اختبارات الواجهة — Frontend Test Automation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أتمتة الواجهة (D-111403 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111403 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق أتمتة اختبارات الواجهة (§5) — طبقاتها الخمس ومبدأ القبول الحاكم — **"لا يُعتبر اختبار الواجهة مكتملاً إذا تجاهل تجربة اللغة العربية واتجاه RTL"** — بالحرفية: **"هذه أدوات مرشحة للتقييم، وليست أدوات مثبتة أو معتمدة"** — بجرد فعلي.

## النطاق

المرشحون الستة · الطبقات الخمس · مبدأ RTL.

## التفاصيل التقنية

### 1) المرشحون (§5.1 — الستة)

Vitest (Unit) · React Testing Library (Component) · Playwright (Browser E2E) · MSW (API Mocking) · axe-core (Accessibility) · TypeScript Compiler (Static Type Checking) — والجسد: **Vitest وtsc منفذان فعلاً** (vitest ×3 حزم + typecheck بالCI) والبقية غير مثبتة (نمط جرد السلف) — وtypecheck حي (`pnpm --filter @nexus/web typecheck` — ci.yml).

### 2) طبقات الاختبار (§5.2 — A..E)

**A. Unit** (Utility · Validation · Transformers · Business Logic · Formatting · Permission Helpers — **والحي نمطاً: utilities.test.ts يختبر cn/isRtlLocale/slugify نمط الوظائف النقية**) · **B. Component** (Login Form · Search Input · Building Block Card · Product Submission Form · Approval Status Badge · Navigation — غير منفذة بقرار ADR-111203 السلفي) · **C. Frontend Integration** (Form+Validation+Mock · Search+Filters+Results · Auth State+Protected Routes · Language Switcher+RTL) · **D. Accessibility** (Keyboard · Labels · ARIA · Contrast · Focus · Screen Reader) · **E. Arabic and RTL** (Rendering · Direction · Mixed Text · Number/Date Formatting · Validation Messages · Navigation Alignment · Bidirectional) — **ومبدأ القبول الحاكم: "لا يُعتبر اختبار الواجهة مكتملاً إذا تجاهل تجربة اللغة العربية واتجاه RTL"** — متسق مع حرفية RTL السلفية (§15.2 — D-111210) والجسد الحي (direction.ts + isRtlLocale).

## الاعتماديات

[frontend-testing-specification.md](../frontend-testing-specification.md) — D-111203 السلفي · [../../../../frontend/](../../frontend/) — الوحدات الحية · قرار ADR-111402.

## معايير القبول

AC-03 (تحديد استراتيجية Frontend Testing) — الستة والخمس ومبدأ RTL بالحرفية.

## المراجع

- [../../../../../packages/utilities/tests/utilities.test.ts](../../../../../packages/utilities/tests/utilities.test.ts) — الحي · [e2e-testing-strategy.md](e2e-testing-strategy.md) — D-111407 · قرار ADR-111402.
