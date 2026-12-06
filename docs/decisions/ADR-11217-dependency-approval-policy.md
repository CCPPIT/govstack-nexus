# ADR-11217: سياسة اعتماد الاعتماديات (Dependency Approval Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11217 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§9: **"لا ينبغي إضافة مكتبة جديدة دون تقييم"** — القائمة العشرية (Business Need..Lock-in) والمستويات التسعة (Standard Review..Platform and Supply Chain Review) وقالب القرار العشاري — والجسد: كل حزمة قائمة أضيفت بقرارات معتمدة سلفاً (REP/BE) — و§4.2: "منع إضافة حزم غير ضرورية" — و§26: تثبيت الحزم محظور.

## بيان المشكلة (Problem)

أي سياسة اعتماد تمنع التضخم والتسريب؟

## محددات القرار (Decision Drivers)

الحرفية (لا إضافة بلا تقييم) · العشرية والتسعة · Excessive Dependencies (Medium) · Malicious Package (Critical) · §26.

## البدائل (Options)

1. **إضافة حرة للمكتبات** — مرفوض: الحرفية صريحة — Excessive وMalicious.
2. **تقييم شكلي (سطر واحد)** — مرفوض: العشرية صريحة — Lock-in وAlternatives إلزامية.
3. **نفس المستوى للجميع** — مرفوض: التسعة صريحة — Cryptography ≠ Utility.

## القرار المقترح (Proposed Decision)

سياسة **التقييم-العميق-المتدرج**: كل اعتماد جديد يمر القائمة العشرية كاملة — بمستواه من التسعة (Core Framework → Architecture Review · Cryptography → Security Specialist · AI SDK → Architecture and Data Privacy...) — ويوثق بقالب القرار العشاري — والسجل (DEP-016) يحمل Approval Status وLast Reviewed — والإضافة الآن: صفر (§26) — التفصيل: [DEP-007](../engineering/development-environment/dependencies/dependency-approval-checklist.md).

## العواقب (Consequences)

إيجابية: كل حزمة مبررة وقابلة للتتبع. سلبية: مسار أطول للإضافة — مقصود هندسياً.

## المخاطر (Risks)

Excessive Dependencies (Medium) وMalicious Package (**Critical — §25**) — Package Review يعالج.

## الأثر الأمني (Security Impact)

البنود Security وMaintenance وAlternatives فلاتر إلزامية.

## الأثر التشغيلي (Operational Impact)

لا حزم بلا حاجة — الجذر نحيف مستدام.

## الأثر على الاختبار (Testing Impact)

كل إضافة تمر الحزمة الحية قبل الدمج (§14.2).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-007](../engineering/development-environment/dependencies/dependency-approval-checklist.md).
