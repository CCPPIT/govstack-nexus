# ADR-111101: معمارية جودة الكود الموحدة (Unified Code Quality Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111101 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§2.1 المبدأ: **"Code Quality must be automated, measurable, reviewable, and continuously enforced."** و§4.1 الطبقات الخمس و§4.2 السير والمبدأ المهم: **"اجتياز الفحوصات الآلية لا يعني أن الكود صحيح وظيفياً أو آمناً بشكل مطلق"** — والجسد: الطبقات منفذة جزئياً بقوة (ruff/ESLint/tsc/pre-commit/ci.yml/فاحصا layers وmodule-graph) — و§20: لا تثبيت ولا تكوين.

## بيان المشكلة (Problem)

أي معمارية جودة موحدة تُعتمد فوق الجسد القائم؟

## محددات القرار (Decision Drivers)

المبدأ الحاكم · الطبقات الخمس · الحرفية المنعّة (الاجتياز ≠ الصحة المطلقة) · الجسد المنفذ · §20.

## البدائل (Options)

1. **جودة يدوية بالمراجعة حصراً** — مرفوض: المبدأ "automated" حرفياً — وتوزيع المراجعة الأحادي.
2. **منظومة ضخمة فورية (كل الأدوات الآن)** — مرفوض: §20 (لا تثبيت ولا تكوين) — التدرج بقرارات.
3. **بلا معمارية موحدة** — مرفوض: الطبقات صريحة — التشتت يعارض "One Project".

## القرار المقترح (Proposed Decision)

معمارية **الطبقات-الخمس-المتدرجة**: Standards → Developer Tooling → Static Analysis → Automated Validation → CI Governance — والجسد القائم (ruff · ESLint Flat · pre-commit · ci.yml · الفاحصان المعماريان) نواة معتمدة نمطاً — والفجوات (النوع · SAST · Coverage · Complexity) بقراراتها المعلقة — والاجتياز دائماً "مجموعة محددة من الفحوصات المعتمدة" لا ضماناً مطلقاً — التفصيل: [CQ-001](../engineering/development-environment/quality/code-quality-architecture.md).

## العواقب (Consequences)

إيجابية: الجودة دورة تطوير لا مرحلة لاحقة — النواة حية فعلاً. سلبية: بلا اكتمال فوري — الفجوات بقراراتها.

## المخاطر (Risks)

Architecture Rule Overreach (§19) — "قواعد مرتبطة بمخاطر حقيقية" تعالج.

## الأثر الأمني (Security Impact)

طبقة SAST ضمن المعمارية (بقرار ADR-111107) — الأمن منذ التصميم.

## الأثر التشغيلي (Operational Impact)

البطارية ×38 نمط التشغيل اليومي — بلا عبء جديد.

## الأثر على الاختبار (Testing Impact)

pytest/vitest جزء الطبقة الرابعة — الحي 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-001](../engineering/development-environment/quality/code-quality-architecture.md).
