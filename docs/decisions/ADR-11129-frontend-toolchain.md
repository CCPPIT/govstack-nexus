# ADR-11129: عتاد الواجهة الأمامية على المحطة (Frontend Toolchain)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11129 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§10 السلسلة الحرفية (Node→pnpm→Turborepo→Next+React→TS→ESLint+Prettier→**Vitest + Playwright**) والقدرات السبع — والقائم: كل حلقة بقيودها المعلنة حية إلا Playwright (مرشح — فجوة E2E).

## بيان المشكلة (Problem)

كيف تُحكم سلسلة الواجهة على المحطة دون تثبيت، ومع Playwright معلاً؟

## محددات القرار (Decision Drivers)

القيود المعلنة (engines · packageManager · next ^15.1) · §23 (Installing Node محظور) · "الأدوات النهائية والإصدارات تحتاج Compatibility Audit" (DERS-004 حرفياً) · قرار E2E المفتوح.

## البدائل (Alternatives)

1. **تثبيت السلسلة الآن** — مرفوض: §23.
2. **اعتماد Playwright فوراً** — مرفوض: قرار E2E معلق — "Vitest + Playwright" سلسلة التصميم حصراً.
3. **تغيير حلقات السلسلة (Bun/Nx)** — مرفوض: يخالف السجل المعلن والقرارات المعتمدة.

## القرار المقترح (Proposed Decision)

سلسلة الواجهة كما في §10 بالأدلة الفعلية لكل حلقة — Playwright جزء التصميم بقرار معلاً مستقل — والقدرات السبع بحالتها الحية — التفصيل: [WSA-008](../engineering/development-environment/workstation/frontend-toolchain-specification.md).

## العواقب (Consequences)

إيجابية: سلسلة مثبتة فعلياً عبر 22 اختباراً وبناءاً. سلبية: Browser Testing وE2E يبقيان فجوتين بقراريهما.

## المخاطر (Risks)

انجراف الإصدارات — Compatibility Audit قبل أي تغيير.

## الأثر الأمني (Security Impact)

frozen-lockfile + حوكمة إضافة Tailwind/ESLint ضمن ADR-11126.

## الأثر التشغيلي (Operational Impact)

أوامر السلسلة موحدة (turbo) وتعمل بPowerShell وMakefile معاً.

## الأثر على الاختبار (Testing Impact)

vitest حي 22 + build حي — الإطار E2E المستقبلي يتبع قراره.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-008](../engineering/development-environment/workstation/frontend-toolchain-specification.md).
