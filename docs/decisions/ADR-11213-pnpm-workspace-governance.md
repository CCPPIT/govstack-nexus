# ADR-11213: حوكمة مساحة عمل pnpm (pnpm Workspace Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11213 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§5.3 النطاقات الخمسة والحرفية: **"يجب تجنب وضع جميع المكتبات في Root `package.json` دون حاجة"** — والجسد: pnpm-workspace.yaml (apps/* · packages/* — REP-001/005) + الجذر بثلاث أدوات فقط (turbo/prettier/vitest) + web deps ×9 (next/react/react-dom + @nexus ×6) — وturbo.json (build dependsOn ^build · dev persistent) — و§26: تعديل package.json محظور.

## بيان المشكلة (Problem)

أي حوكمة نطاقات workspace تُعتمد دون تضخم الجذر؟

## محددات القرار (Decision Drivers)

الحرفية المنعّة · النطاقات الخمسة · الجسد الموزع فعلاً · REP-001/005 · §26.

## البدائل (Options)

1. **جذر مركزي لكل المكتبات** — مرفوض: الحرفية صريحة — يهدم العزل.
2. **إضافة docs-site/مساحات جديدة الآن** — مرفوض: §26 — بقرار عند الحاجة ("docs-site لاحقاً" بالتعليق الحرفي).
3. **بلا قواعد نطاقات** — مرفوض: §5.3 صريح — الفوضى تعارض التوحيد.

## القرار المقترح (Proposed Decision)

حوكمة **النطاقات-الخمسة-الموزعة**: Root (الأدوات المشتركة ×3 فقط) · Application (web) · Shared Packages (@nexus ×9) · Development (typescript/eslint/tailwindcss) · Workspace (@nexus/* الداخلي) — وكل حزمة جديدة بمسؤولية موثقة وبقرار — والجذر يظل نحيفاً — التفصيل: [DEP-002](../engineering/development-environment/dependencies/javascript-dependency-strategy.md).

## العواقب (Consequences)

إيجابية: العزل محفوظ — الجذر نحيف معتمد نمطاً. سلبية: بلا توسع — بقراراته.

## المخاطر (Risks)

Excessive Dependencies (Medium — §25) — "منع إضافة حزم غير ضرورية" يعالج.

## الأثر الأمني (Security Impact)

النطاق المحدود يقلص سطح التتبع — القفل يحسم كل حزمة.

## الأثر التشغيلي (Operational Impact)

turbo القائم يبني بالترتيب — بلا تغيير.

## الأثر على الاختبار (Testing Impact)

turbo run test عبر المساحات — كما هو.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-002](../engineering/development-environment/dependencies/javascript-dependency-strategy.md).
