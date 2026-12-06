# ADR-1104 — سلسلة أدوات الواجهة الأمامية (Frontend Toolchain)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1104 |
| **الوثيقة التفصيلية** | [toolchain-compatibility-matrix](../engineering/devops/toolchain-compatibility-matrix.md) |
| **المرحلة** | MVB-PH11 |

## السياق (Context)

§3.1 تعرف Frontend: Node.js + pnpm + Turborepo + Next.js + TypeScript + Vitest/Playwright + ESLint/Prettier — والفعلي: كلها قائمة وتعمل (Next 15.5.29 · React 19 · TS 5.7 · turbo 2.3.3 · vitest 22 · build ناجح).

## بيان المشكلة (Problem Statement)

كيف تثبت سلسلة أدوات الواجهة — فتتسق من الالتزام حتى النشر ولا تتفرع أدوات الاختبار؟

## محددات القرار (Decision Drivers)

المكدس §3.1 حرفياً · الجسد الفعلي العاملة (build/typecheck/lint/format/test ناجحة) · pnpm@9.15.9 مثبت-صراحة · قواعد REP-006 (frozen-lockfile) · Playwright مقترحة-مرشحة (§3.1 — لا تثبيت — D-43).

## البدائل (Alternatives)

npm/yarn بدل pnpm — كسر lockfile وpackageManager وREP-006 · webpack خام بلا turbo — كسر monorepo المعتمد · **السلسلة القائمة معياراً + Playwright قرار لاحق**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: **سلسلة الواجهة القائمة معياراً حرفياً §3.1 (Node LTS · pnpm@9.15.9 · Turborepo · Next ^15 · React ^19 · TS ^5.7 · Vitest · ESLint/Prettier) — توافقها مثبت فعلياً (DEV-003) وأوامرها آلية (lint/typecheck/test/build/format) — Playwright (E2E) أداة-مرشحة تتبع مسار اعتماد الأدوات عند أول نطاق E2E معتمد (D-43) — لا استبدال ولا إضافة الآن (§25)**.

## العواقب (Consequences)

- **إيجابية:** سلسلة عاملة مثبتة لا تُجدل؛ orquestra turbo موحدة.
- **سلبية:** E2E مؤجل — مقصودة بنطاقه.
- **التفعيل:** بنطاق E2E المعتمد (D-43).

## المخاطر (Risks)

- أداة اختبار موازية تتسلل للحزم — يعالج بقواعد الحزم (DEV-006) وفاحص الحدود.

## الأثر الأمني (Security Impact)

frozen-lockfile يمنع حقن اعتماديات زائفة بالبناء — قاعدة REP-006 حرفياً.

## الأثر التشغيلي (Operational Impact)

بناء موحد تحققياً بالCI يمنع انحرافات النشر المستقبلية.

## الأثر على الاختبار (Testing Impact)

vitest 22 حية بالسلسلة — E2E يضاف بنمطها عند الاعتماد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26).
