# ADR-111103: سياسة تنسيق Prettier (Prettier Formatting Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111103 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§6.3: **"Prettier مسؤول عن Formatting وليس عن اكتشاف جميع الأخطاء البرمجية"** والقواعد الخمس والحرفية: **"يجب تجنب تداخل مسؤوليات ESLint وPrettier"** — والجسد: .prettierrc.json قائمة (printWidth 120 · tabWidth 2 · semi · singleQuote false · trailingComma "all" · arrowParens "always" · endOfLine "lf" · proseWrap "preserve") + .prettierignore + ci.yml (format:check) + pre-commit (mirrors-prettier) — و§20.

## بيان المشكلة (Problem)

أي سياسة تنسيق تُعتمد بلا تداخل مع ESLint؟

## محددات القرار (Decision Drivers)

الحرفية (لا تداخل) · القواعد الخمس · الجسد القائم (القائمة كاملة) · §19 Conflicting Formatters · §20.

## البدائل (Options)

1. **ESLint للتنسيق (دمج الأدوات)** — مرفوض: الحرفية صريحة — تداخل وتضارب.
2. **تعديل .prettierrc.json (تضييق printWidth مثلاً)** — مرفوض: §20 (لا تعديل Configuration) — القائمة معتمدة نمطاً.
3. **تنسيق يدوي** — مرفوض: Automated Formatting (CQ-002 الأهداف) — الشكلية.

## القرار المقترح (Proposed Decision)

سياسة **Prettier-حصراً-للتنسيق**: كل قواعد الشكل لPrettier (القائمة القائمة نمطاً معتمداً: 120/2/semi/double/lf) — وESLint جودة حصراً — وruff-format لPython — ومراجعة أي تغيير قواعد تنسيق بقرار (Consistent formatting across packages — format:check بالCI وpre-commit) — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).

## العواقب (Consequences)

إيجابية: لا تضارب (§19) — التنسيق آلي منفذ فعلاً. سلبية: بلا تخصيص جديد — بقراراته.

## المخاطر (Risks)

Conflicting Formatters (§19) — "فصل مسؤوليات الأدوات" تعالج حرفياً.

## الأثر الأمني (Security Impact)

endOfLine lf وتوحيد الملفات يقلل ضوضاء الفروق الأمنية.

## الأثر التشغيلي (Operational Impact)

format:check بالCI القائم — بلا تغيير.

## الأثر على الاختبار (Testing Impact)

التنسيق لا يعدل السلوك — الحزمة الحية كما هي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).
