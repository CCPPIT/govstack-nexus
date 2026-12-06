# ADR-1133: استراتيجية إصدار pnpm (pnpm Version Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1133 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

القائم فعلاً: **"packageManager": "pnpm@9.15.9" مثبت-صراحة** (أقوى شكل توحيد في npm) + pnpm-lock.yaml (2946 سطراً) + frozen-lockfile بCI + Corepack مرشحاً ب§5.2 — و§20: "pnpm Version Strategy — Pending".

## بيان المشكلة (Problem)

كيف تُدار إصدارات pnpm نفسها (ترقية مستقبلية · Corepack) دون كسر السجل؟

## محددات القرار (Decision Drivers)

packageManager القائم · قرار ADR-1132 المرتبط (Corepack) · §24 (لا تثبيت pnpm) · سجل القفل الحي.

## البدائل (Alternatives)

1. **ترقية pnpm الآن** — مرفوض: §24 + "الأدوات النهائية والإصدارات تحتاج Compatibility Audit".
2. **إسقاط packageManager** — مرفوض: يهدم التوحيد القائم.
3. **Corepack إلزامياً الآن** — مرفوض: مرتبط بقرار المدير (ADR-1132).

## القرار المقترح (Proposed Decision)

الإصدار الموحد عبر packageManager الحرفي (9.15.9) كما هو — القفل frozen-lockfile — أي ترقية بمراجعة توافق وتجديد lockfile معتمداً — وCorepack المسار المكمل بقرار ADR-1132 — التفصيل: [FE-003](../engineering/development-environment/frontend/package-management-specification.md).

## العواقب (Consequences)

إيجابية: التوحيد القائم الحي يبقى. سلبية: مسار الترقية معلق ببوابته.

## المخاطر (Risks)

Lockfile انجراف — frozen-lockfile بCI يمنع.

## الأثر الأمني (Security Impact)

تثبيت إصدار معلن يمنع حقن مدير مُسخَّر (التوريد الأمني).

## الأثر التشغيلي (Operational Impact)

pnpm -v متطابق لكل مطور (setup-dev يفحص).

## الأثر على الاختبار (Testing Impact)

22 اختبار vitest ببيئة موحدة — reproducibility.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-003](../engineering/development-environment/frontend/package-management-specification.md).
