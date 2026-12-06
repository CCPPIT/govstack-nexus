# ADR-11107: استراتيجية تطوير الـMonorepo (Monorepo Development Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11107 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

قرارا REP-001 (Monorepo) وREP-005 (pnpm) معتمدان بسجلات 10.x — والفعلي: pnpm-workspace.yaml (apps/* + packages/*) · turbo.json (مهام بذاكرة) · تسع حزم وثلاثة تطبيقات · §16 المستهدف يقابل الهيكل القائم.

## بيان المشكلة (Problem)

كيف تُدار مساكن المنصة الموحدة (apps/packages/integrations) دون تشتت المستودعات أو كسر حدود المساكن؟

## محددات القرار (Decision Drivers)

Separation of Concerns (§2) · حدود المساكن (§6.3/§7.3) · turbo.json المهام المنسقة · هيكل §16 المقابل.

## البدائل (Alternatives)

1. **تقسيم لمستودعات متعددة (polyrepo)** — مرفوض: يخالف REP-001 ويكسر مرجعية العقد المشتركة.
2. **الانتقال إلى Nx** — مرفوض: turbo ^2.3.3 معلن ويعمل — بلا حاجة مثبتة للتغيير.
3. **إعادة هيكلة الأدلة لتطابق شجرة §16 حرفياً** — مرفوض: §21 يمنع التعديل والفعلي أدغن أصلاً (DEA-013).

## القرار المقترح (Proposed Decision)

Monorepo موحد كما هو: apps/* (web · docs-site · backend) + packages/* (تسع حزم) + integrations/ هيكلياً (ملؤه مؤجل D-38) — المهام عبر turbo (build/dev/typecheck/test/lint/format:check) — أي مسكن جديد بقرار ADR يحدد حدوده — التفصيل: [DEA-013](../engineering/development-environment/target-directory-structure.md).

## العواقب (Consequences)

إيجابية: مرجعية عقد واحدة وذكرة بناء (turbo cache) وPRs شاملة. سلبية: اتساع صلاحيات التعديل — يضبطه عمل الفروع والمراجعة.

## المخاطر (Risks)

تشابك اعتماديات المساكن — pnpm workspace + قيود الإصدارات يضبطانه.

## الأثر الأمني (Security Impact)

حدود مساكن تمنع تسرب أدوار (واجهة لا تمس القاعدة — DEA-012).

## الأثر التشغيلي (Operational Impact)

أوامر موحدة من الجذر (turbo · Makefile) بلا تنقل بين مستودعات.

## الأثر على الاختبار (Testing Impact)

turbo run test يفصل اختبارات المساكن بذاكرة مشتركة — والخلفية مستقلة بpytest.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-013](../engineering/development-environment/target-directory-structure.md).
