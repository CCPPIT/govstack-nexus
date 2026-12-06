# مواصفة عتاد الواجهة الأمامية على المحطة (Frontend Toolchain Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة عتاد الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

سلسلة عتاد الواجهة (§10) والقدرات السبع — "Vitest + Playwright" بالسلسلة الحرفية — وPlaywright مرشح غير معتمد (فجوة E2E — DERS-004) والقائم vitest فعلياً.

## النطاق

التصميم — **بلا تثبيت Node أو إضافات** (§23 حرفياً) — والسلسلة القائمة فعلياً بقيودها المعلنة.

## التفاصيل التقنية

### السلسلة الحرفية (§10)

```text
Windows → Node.js → pnpm → Turborepo → Next.js + React → TypeScript → ESLint + Prettier → Vitest + Playwright
```

### الأدلة الفعلية لكل حلقة

Node.js (engines ≥20.11 · CI node 20) → pnpm (9.15.9 packageManager · lockfile 2946) → Turborepo (^2.3.3 · turbo.json المهام) → Next.js + React (^15.1 / ^19 · apps/web) → TypeScript (^5.7 · typecheck حي) → ESLint + Prettier (eslint.config.mjs + packages/eslint-config · format:check حي) → **Vitest قائم** (22 اختباراً: 7+6+9) **+ Playwright مرشح** (بلا اعتماد — DERS-016 قرار مفتوح).

### القدرات السبع (§10 حرفياً — بالأدلة)

| القدرة | الدليل الفعلي |
|---|---|
| Frontend Development Server | dev = turbo run dev — قائم |
| Type Checking | typecheck = turbo run typecheck — قائم |
| Linting | lint = turbo run lint — قائم |
| Formatting | format/format:check — قائم حي |
| Unit Testing | test = turbo run test — 22 حية |
| Browser Testing | Chromium-based مرشح ([WSA-012](browser-api-tooling-specification.md)) — بلا تشغيل فعلي |
| Production Build Validation | build — **Compiled successfully (حي)** |

### قواعد العزل المرتبطة

قواعد العزل الست الواجهية (DEA-003 §6.3) قاهرة — والاعتماديات عبر pnpm حصراً — والاستهلاك ضمن [إدارة الموارد WSA-015](resource-management-specification.md).

## الاعتماديات

[ADR-11129 عتاد الواجهة](../../../decisions/ADR-11129-frontend-toolchain.md) · [DERS-004 متطلبات الواجهة](../requirements/frontend-requirements.md) (FR-FE-001..010) · [ADR-11104 استراتيجية التشغيل](../../../decisions/ADR-11104-frontend-runtime-strategy.md).

## معايير القبول

- **AC-09**: تحديد Frontend Toolchain — السلسلة والقدرات السبع أعلاه بالأدلة.
- صفر تثبيت — القيود المعلنة كما هي (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [DERS-004 متطلبات الواجهة](../requirements/frontend-requirements.md).
