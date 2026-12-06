# ADR-1349: مراقبة أداء الواجهة (Performance Monitoring)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1349 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§18 المجالات العشرة والحرفية: **"لا يتم وضع أهداف رقمية نهائية للأداء قبل تحديد NFRs وقياس Baseline"** — والقائم: build حي (2.2s) + turbo cache + transpilePackages + Server-first — لا أدوات قياس مثبتة.

## بيان المشكلة (Problem)

متى وكيف تُقاس الأداءات وتُحدد الأهداف دون أرقام عشوائية؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (NFRs أولاً) · §24 (لا تثبيت) · Overengineering High · بيئة التشغيل الفعلية معلقة.

## البدائل (Alternatives)

1. **وضع أهداف (LCP<2s مثلاً) الآن** — مرفوض: الحرفية صريحة — بلا Baseline.
2. **تثبيت أدوات قياس الآن** — مرفوض: §24 + بيئة حية معلقة.
3. **تجاهل الأداء حتى الإنتاج** — مرفوض: "إعداد البيئة لمراقبة" حرفياً — الأساس البنيوي (Server-first) قائم.

## القرار المقترح (Proposed Decision)

التسلسل الحرفي: NFRs (بمستندات المتطلبات) → Baseline قياس فعلي (ببيئة تشغيل معتمدة) → أهداف رقمية → أدوات المراقبة (ببوابة §9.3) — والأساس البنيوي القائم (قسمة الحزم · Server-first · cache) هو "الإعداد" الحرفي — التفصيل: [FE-015](../engineering/development-environment/frontend/performance-specification.md).

## العواقب (Consequences)

إيجابية: أرقام مستقبلية مؤسسة بالقياس لا بالتمني. سلبية: بلا Baseline الآن — موثق بالحرفية.

## المخاطر (Risks)

Overengineering وSlow Build — التسلسل والـcache يعالجان.

## الأثر الأمني (Security Impact)

لا أثر مباشر — أدوات القياس الخارجية تخضع للسياسات.

## الأثر التشغيلي (Operational Impact)

build بوابة حية — أرقامها أول Baseline بنائي.

## الأثر على الاختبار (Testing Impact)

Performance Tests فجوة معلنة (tests/performance) — تفعيلها بعد Baseline بقرار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-015](../engineering/development-environment/frontend/performance-specification.md).
