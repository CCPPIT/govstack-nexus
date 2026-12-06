# ADR-11223: حوكمة الحزم الداخلية (Internal Package Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11223 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§16.1 القواعد الثمانية و§16.2 الرسم والحرفية: **"يجب أن يكون اتجاه الاعتماد واضحاً، وأن تتجنب الحزم المشتركة الاعتماد على تطبيقات أعلى منها في البنية"** — والجسد المنفذ: @nexus ×9 باتجاه نازل (web → ui → design-system + utilities → shared-types · api-contracts/shared-types صفر deps — فحص آلي) + فاحص module-graph السلفي (بلا حلقات) — و§26: تعديل package.json محظور.

## بيان المشكلة (Problem)

أي حوكمة داخلية تُعتمد لحماية الرسم؟

## محددات القرار (Decision Drivers)

الحرفية (اتجاه واضح · لا صعود) · القواعد الثمانية · الرسم المنفذ · فاحص module-graph · §26.

## البدائل (Options)

1. **حزم تعتمد apps/** — مرفوض: الحرفية صريحة — حلقة صعود.
2. **تكرار شيفرة بدل حزم** — مرفوض: القاعدة (1) صريحة — Unnecessary Services السلفي.
3. **Public API مفتوح بالكامل** — مرفوض: القاعدة (4) صريحة — التفاصيل غير المستقرة تتسرب.

## القرار المقترح (Proposed Decision)

حوكمة **الاتجاه-النازل-المفحوص**: كل حزمة @nexus بمسؤولية موثقة وPublic API محدد واعتماد نازل حصراً — والرسم §16.2 معيار مفحوص آلياً (فاحص module-graph يكشف أي حلقة أو صعود) — والنشر الخارجي (إن وافق) بVersioning Strategy مستقل بقرار — التفصيل: [DEP-014](../engineering/development-environment/dependencies/internal-package-governance.md).

## العواقب (Consequences)

إيجابية: البنية الطبقية محمية آلياً — الرسم معتمد نمطاً. سلبية: بلا نشر خارجي — بقراره.

## المخاطر (Risks)

Excessive Dependencies (Medium — §25) — "عدم تكرار الشيفرة دون مبرر" يعالج.

## الأثر الأمني (Security Impact)

الرسم المفحوص يمنع تسرب الاعتماديات الداخلية للطبقات الأعلى.

## الأثر التشغيلي (Operational Impact)

turbo build بالترتيب النازل — كما هو.

## الأثر على الاختبار (Testing Impact)

vitest عبر المساحات — فاحص الرسم ضمن البطارية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-014](../engineering/development-environment/dependencies/internal-package-governance.md).
