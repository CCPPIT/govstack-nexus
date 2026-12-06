# ADR-111102: استراتيجية تكوين ESLint (ESLint Configuration Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111102 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§6.2 مهام ESLint السبع (unused · suspicious · consistent imports · React/Next · hooks · accessibility · project conventions) والهدف المعلن eslint.config.js والحرفية: **"لا يعني ذلك أن الملف موجود أو تم إنشاؤه"** — والجسد الفعلي: **Flat Config قائمة فعلاً** — packages/eslint-config/index.js (tseslint.configs.recommended + no-unused-vars warn ^_ + consistent-type-imports + no-console warn) وapps/web/eslint.config.mjs تستهلك @nexus/eslint-config — و§20: لا إنشاء أو تعديل Configuration Files.

## بيان المشكلة (Problem)

أي استراتيجية ESLint تُعتمد فوق القائمة؟

## محددات القرار (Decision Drivers)

المهام السبع · الجسد القائم (Flat مشتركة) · §14 ("اكتشاف الموجود وتجنب الاستبدال") · §20.

## البدائل (Options)

1. **إنشاء eslint.config.js جذري موحد** — مرفوض: يكرر القائم (Flat بالحزمة) — "تجنب استبدال أو تكرار الإعدادات الحالية" حرفياً.
2. **إضافة قواعد React/Next/accessibility الآن** — مرفوض: §20 (لا تعديل) — بقرار بعد البوابة.
3. **ESLint للتنسيق أيضاً** — مرفوض: يخالف الفصل (§6.3) — Prettier مسؤول التنسيق.

## القرار المقترح (Proposed Decision)

استراتيجية **الFlat-المشتركة**: الإعدادات الموحدة بحزمة @nexus/eslint-config (القائمة نمطاً معتمداً) ويستهلكها كل تطبيق — والقواعد الضرورية فقط (§19 Too Many Lint Rules) — وامتداد React/Next rules وaccessibility plugins بقرار معتمد (المهام المتبقية من السبع) — والفصل الحرفي عن Prettier — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).

## العواقب (Consequences)

إيجابية: لا هدم للقائم — الامتداد موثق. سلبية: بلا قواعد React/Next بعد — بقرارها.

## المخاطر (Risks)

Too Many Lint Rules (§19) — "قواعد ضرورية فقط" تعالج.

## الأثر الأمني (Security Impact)

ESLint Security Plugins مرشحة (CQ-006 §8.3 — بقرار SAST).

## الأثر التشغيلي (Operational Impact)

turbo lint القائم كما هو — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

vitest لا يعتمد قواعد جديدة — كما هو.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).
