# ADR-11196: تكامل أوامر Monorepo (Monorepo Command Integration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11196 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§16 المخطط ومسؤوليات Workspaces السبعة والحرفية: **"يجب عدم الخلط بين pnpm Workspace الخاص بـ JavaScript/TypeScript وبين إدارة اعتماديات Python"** — والجسد: apps/{web,docs-site,backend} + packages ×9 + Makefile الذي يفصل فعلاً (test: "بايثون مستقل عن pnpm — القاعدة 6/7 من REP-005" حرفياً) — و§24.

## بيان المشكلة (Problem)

كيف تُنظم أوامر Monorepo عبر نوعي التطبيق دون خلط إدارتين؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (عدم الخلط) · الجسد المنفذ فعلاً (REP-005 القاعدة 6/7) · مسؤوليات Workspaces · §24.

## البدائل (Options)

1. **إدارة موحدة عبر pnpm للجميع** — مرفوض: الحرفية صريحة — Python لا يُدار عبر pnpm.
2. **أوامر منفصلة غير موثقة لكل نوع** — مرفوض: يخالف الواجهة الموحدة والمبدأ.
3. **بلا تنظيم** — مرفوض: المخطط يعالج الفوضى.

## القرار المقترح (Proposed Decision)

نمذجة **الفصل-الموحد**: واجهة الأوامر الموحدة (ADR-11186) تخاطب كل Workspace بلغته الأصلية خلف الأوامر الموحدة — pnpm للأدلة JS/TS (web · docs-site · packages) وpip/venv للBackend (مستقل حرفياً) — ومسؤوليات Workspaces السبعة مرجع التنظيم — والجسد (Makefile/dev-commands) نمطاً معتمداً — التفصيل: [LDW-002](../engineering/development-environment/workflow/developer-command-architecture.md).

## العواقب (Consequences)

إيجابية: القاعدة 6/7 معتمدة معمارياً — بلا خلط. سلبية: بلا توسعة أوامر الآن — بقرارها.

## المخاطر (Risks)

Complex Developer Workflow (High) — الوحدة خلف الفصل تعالج.

## الأثر الأمني (Security Impact)

عزل إدارتين يحد من أثر تسريب واحدة.

## الأثر التشغيلي (Operational Impact)

الجسد القائم يطبق النمط — بلا تغيير.

## الأثر على الاختبار (Testing Impact)

test ببايثون مستقل (حرفياً) — vitest عبر pnpm — الفصل قائم.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-002](../engineering/development-environment/workflow/developer-command-architecture.md).
