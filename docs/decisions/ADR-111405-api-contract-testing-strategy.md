# ADR-111405: استراتيجية اختبار العقود للأتمتة (API Contract Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111405 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§7.3 الأدوات الأربعة (OpenAPI Validator · Schemathesis · Pact · Prism) والمتطلبات العشرة (§7.4) والحرفية الحاكمة: **"لا يُسمح باعتبار تغيير العقد آمناً دون تحليل أثره على المستهلكين"** — والجسد: العقود الحية (api-v1.yaml) + tests/contract README placeholder (بلا اختبارات — §26).

## بيان المشكلة (Problem)

أي استراتيجية عقود تُعتمد بمسار الأتمتة؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (تحليل الأثر إلزامي) · المتطلبات العشرة (Detect Breaking Changes) · سلف ADR-111208 (OpenAPI-أولاً — لا flip) · §26.

## البدائل (Options)

1. **Pact فوراً** — مرفوض: سلفاً Optional حرفياً (بلا مستهلكين خارجيين فعليين) — لا flip.
2. **العقود بلا تحقق آلي للأبد** — مرفوض: Stage 08 (Must) وQG-006 (Block) — لا مسار بلا عقود.
3. **تجاهل تحليل الأثر** — مرفوض: الحرفية صريحة ("لا يُسمح باعتبار تغيير العقد آمناً دون تحليل أثره").

## القرار المقترح (Proposed Decision)

استراتيجية **OpenAPI-أولاً-بالتحقق-الأثري**: OpenAPI Validator/Schemathesis (نمط السلفي المرجح) — والمتطلبات العشرة إطار القبول — وقاعدة الأثر قيد مطلق (كل تغيير عقد يمر بالتحقق — Contract-Based Selection بD-111413) — والأداة بقرار معتمد (Stage 08 Must عند التفعيل) — التفصيل: [D-111405](../engineering/development-environment/testing/automation/api-contract-testing.md).

## العواقب (Consequences)

إيجابية: لا كسر صامت للواجهة — الأثر محلل إلزامياً. سلبية: بلا تحقق آلي الآن — الأداة بقرارها.

## المخاطر (Risks)

Mock/Real Service Mismatch (§25) — "Contract Testing" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Authentication Requirements بالمتطلبات العشرة — والرفض من Backend (سلفاً).

## الأثر التشغيلي (Operational Impact)

contracts القائمة كما هي — الأداة بقرار.

## الأثر على الاختبار (Testing Impact)

Shard 4 (API Contract — D-111413) — QG-006 بوابة الدمج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111405](../engineering/development-environment/testing/automation/api-contract-testing.md).
