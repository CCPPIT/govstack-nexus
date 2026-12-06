# ADR-11190: معمارية سكربتات PowerShell (PowerShell Script Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11190 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§15.1 الهيكل العشري المقترح والحرفية: **"هذا تصميم مستقبلي، وليس ملفات تم إنشاؤها"** — و§15.2 العشرية و§15.3 المستويات الأربعة والحرفية: **"يجب أن تتطلب العمليات Destructive موافقة صريحة وتأكيداً واضحاً"** — والجسد: السكربتات الثلاث القائمة (dev-commands · dev-up · setup-dev — ROOT-011) بمتطلبات ملباة فعلياً (Stop · exit 1 · ValidateSet · بلا أسرار) — و§24: Workflow Scripts NOT AUTHORIZED.

## بيان المشكلة (Problem)

أي معمارية سكربتات تُعتمد وكيف تتوسع بمعايير موحدة؟

## محددات القرار (Decision Drivers)

الحرفية (تصميم مستقبلي) · العشرية معياراً · المستويات الأربعة (Destructive موافقة) · Excessive Automation (Medium — "Simple Script Architecture") · §24.

## البدائل (Options)

1. **إنشاء السكربتات العشرة الآن** — مرفوض: §24 حصراً (سكربتات فعلية محظورة) — NOT AUTHORIZED.
2. **اعتماد الثلاثة نهائياً كما هي بلا معايير توسعة** — مرفوض جزئياً: المعايير العشرية إلزامية لأي سكربت لاحق.
3. **أتمتة غنية متعددة الطبقات** — مرفوض: "ألا تتحول الأتمتة إلى طبقة معقدة تخفي الأخطاء" حرفياً.

## القرار المقترح (Proposed Decision)

معمارية **المعايير-أولاً**: السكربتات الثلاث القائمة تتجمد (§24) — والهيكل المقترح (العشري أو dev:*) تصميم مستهدف يُنفذ بقرار معتمد — وكل سكربت جديد يلتزم العشرية حرفياً — ومستوى كل عملية معلن (Read-Only → Destructive) — وDestructive بموافقة صريحة وتأكيد — والبساطة قيد معماري — التفصيل: [LDW-011](../engineering/development-environment/workflow/powershell-automation-specification.md).

## العواقب (Consequences)

إيجابية: معايير توسعة جامعة تمنع السكربتات العشوائية. سلبية: بلا سكربتات جديدة — NOT AUTHORIZED حرفياً.

## المخاطر (Risks)

Excessive Automation (Medium — §23) — Simple Script Architecture تعالج.

## الأثر الأمني (Security Impact)

No Embedded Secrets وLogging Without Sensitive Data معياران منفذان نمطاً.

## الأثر التشغيلي (Operational Impact)

الثلاثة القائمة واجهة Windows الرسمية — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

بلا أثر مباشر — الاختبار عبر أوامر الجذر القائمة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-011](../engineering/development-environment/workflow/powershell-automation-specification.md).
