# ADR-11104: استراتيجية بيئة تشغيل الواجهة (Frontend Runtime Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11104 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

المكدس المقترح §3.1: Node.js · pnpm · Turborepo · Next.js + React · TypeScript — والجرد يثبت سجلاً معلناً صارماً: engines node>=20.11.0 · packageManager pnpm@9.15.9 · next ^15.1 · react ^19 · ts ^5.7 · turbo ^2.3.3.

## بيان المشكلة (Problem)

كيف تُدار إصدارات بيئة الواجهة دون انجراف، مع بقاء "لا يتم اعتماد أرقام الإصدارات قبل مراجعة التوافق الفعلي" (§5 المرحلة 11) قاهرة؟

## محددات القرار (Decision Drivers)

Reproducibility · Dependency Isolation · سجل pnpm-lock.yaml (2946 سطراً) · frozen-lockfile بCI · §21 (لا ترقيات).

## البدائل (Alternatives)

1. **npm أو yarn** — مرفوض: يخالف قرار REP-005 المعتمد والسجل المعلن.
2. **Bun/Deno** — مرفوض: بلا حاجة مثبتة وبتغيير سجل كامل (Simplicity First).
3. **ترقية Node/Next الآن** — مرفوض: §21 + مراجعة التوافق المسبقة إلزامية.

## القرار المقترح (Proposed Decision)

اعتماد السجل المعلن كما هو: Node ≥20.11 (engines) + pnpm 9.15.9 (packageManager مثبت-صراحة) + Turborepo مهام turbo.json + Next/React/TS بقيود package.json — أي تغيير إصدار يمر بمراجعة توافق وقرار ADR مستقبلي — التفصيل: [DEA-003](../engineering/development-environment/frontend-environment-specification.md).

## العواقب (Consequences)

إيجابية: استنساخ متطابق (lockfile + engines) · CI مستقر. سلبية: أرقام أعلى متاحة تبقى خارج الاعتماد.

## المخاطر (Risks)

انجراف engines عن واقع التطوير — الفحص الآلي (setup-dev.ps1 · CI) يكشفه.

## الأثر الأمني (Security Impact)

frozen-lockfile يمنع حقن اعتماديات غير مراجعة.

## الأثر التشغيلي (Operational Impact)

أمر تشغيل واحد (pnpm run dev) بتوقعات موحدة.

## الأثر على الاختبار (Testing Impact)

22 اختبار vitest حية عبر turbo run test — سقف الاعتماد ثابت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-003](../engineering/development-environment/frontend-environment-specification.md).
