# ADR-1134: استراتيجية توجيه Next.js — App Router (Next.js App Router)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1134 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§8.2: "الاستراتيجية المقترحة هي استخدام App Router" بمبادئها الثمانية — **والفعلي منفذ**: src/app/[locale]/ بحزم البوابات السبع + layouts + error/not-found + [locale]/layout.tsx — وملاحظة تعايش FSD بملاحظة pageExtensions القائمة (next.config.mjs) — وسجل Page Router القديم (src/pages/home/index.ts) شبه فارغ للتوجيه فقط.

## بيان المشكلة (Problem)

أي نمط توجيه يعتمد رسمياً وكيف تُدار بقايا Pages Router؟

## محددات القرار (Decision Drivers)

التنفيذ الفعلي App Router · REP-002 (متعدد البوابات) · §24 (لا تعديل config) · المبادئ الثمانية حرفياً.

## البدائل (Alternatives)

1. **Pages Router رسمياً** — مرفوض: يخالف التنفيذ الفعلي والاستراتيجية المقترحة.
2. **الجمع الكامل بPages حي** — مرفوض: pageExtensions الحصرية قائمة عمداً (تعايش موثق) — التوحيد النهائي بقرار.
3. **حذف src/pages الآن** — مرفوض: §24 (لا تعديل Repository Files).

## القرار المقترح (Proposed Decision)

**App Router الاستراتيجية الرسمية المقترحة** — كما منفذة فعلاً ([locale] + بوابات + layouts + boundaries) — المبادئ الثمانية معيار التطبيق المستقبلي — توحيد بقايا Pages بقرار مستقبلي معتمد — التفصيل: [FE-004](../engineering/development-environment/frontend/nextjs-environment-specification.md).

## العواقب (Consequences)

إيجابية: القرار مؤسس بالأدلة لا بالافتراض. سلبية: مساران توجيه موثقان حتى التوحيد — بأحكام قائمة واضحة.

## المخاطر (Risks)

Excessive Client Components (High) — Rendering Guidelines (§8.2: فصل Server/Client) تعالج.

## الأثر الأمني (Security Impact)

"تطبيق Access Control في المكان الصحيح" (§8.2 حرفياً) — حزم البوابات + التحقق الخلفي.

## الأثر التشغيلي (Operational Impact)

turbo dev/build يعملان بالنمط القائم — لا تغيير.

## الأثر على الاختبار (Testing Impact)

vitest 22 + build حي بالنمط القائم — التوافق مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-004](../engineering/development-environment/frontend/nextjs-environment-specification.md).
