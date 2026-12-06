# ADR-1346: أدوات جودة كود الواجهة (Code Quality Tooling)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1346 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§14 الأدوات الست والبوابات الخمس بتكلفة التشغيل — **والقائمة حية**: ESLint (@nexus/eslint-config مركزية) · Prettier · tsc · EditorConfig · Git Hooks (prettier v3.1.0) — والبوابات الخمس تعمل فعلياً (lint/typecheck/format:check/test/build).

## بيان المشكلة (Problem)

أي تكوين جودة يُعتمد رسمياً وكيف تُوزع بواباته على الخطاف وCI بلا بطء؟

## محددات القرار (Decision Drivers)

القائم الحي · "تحديد تكلفة تشغيل كل Gate" حرفياً · §24 · "وسيلة مساعدة لا بديل عن CI" (عرف المرحلة 11).

## البدائل (Alternatives)

1. **إضافة أدوات (Biome/oxlint) الآن** — مرفوض: §24 + بلا حاجة مثبتة (Overengineering).
2. **تشغيل كل البوابات بالخطاف** — مرفوض: بطء دورة التطوير — يخالف الحرفية §14.
3. **تخفيف البوابات** — مرفوض: "لا يتم دمج التغييرات التي تفشل في Quality Gates الإلزامية".

## القرار المقترح (Proposed Decision)

المجموعة القائمة الرسمية (الأدوات الست + البوابات الخمس) — توزيع التكلفة الحرفية: الخطاف للسريع (تنسيق) · CI للثقيل (tests/build عبر turbo cache) — والاعتماد النهائي للأوزان بقرار — التفصيل: [FE-012](../engineering/development-environment/frontend/code-quality-specification.md).

## العواقب (Consequences)

إيجابية: بوابات حية موزونة — دورة تطوير سريعة. سلبية: أدوات جديدة مستقبلاً تمر ببوابة §9.3.

## المخاطر (Risks)

Slow Build (Medium) — turbo cache الحي يعالج.

## الأثر الأمني (Security Impact)

Lint يسقط الأنماط الخطرة مبكراً (مكمل XSS Prevention).

## الأثر التشغيلي (Operational Impact)

format:check وlint وtypecheck وtest وbuild خمسة كلها خضراء حالياً.

## الأثر على الاختبار (Testing Impact)

بوابة Unit Tests حية (22) — تكلفة الأبواب موثقة بFE-012.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-012](../engineering/development-environment/frontend/code-quality-specification.md).
