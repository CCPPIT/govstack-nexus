# ADR-1350: معايير الوصولية (Accessibility Standards)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1350 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§10.3 الوصولية الست (Keyboard Navigation · Focus Visibility · Color Contrast · Screen Reader Support · Accessible Form Labels · Semantic HTML) + Accessibility Testing بالطبقات (§15.1) + Accessibility Rules بمسؤولية design-system الحرفية (§7.3) + Accessibility Inspection بأدوات المتصفح (§14) — و§20: Pending.

## بيان المشكلة (Problem)

أي معيار وصولية يلتزم به المشروع (دولي/حكومي) وكيف يُتحقق آلياً؟

## محددات القرار (Decision Drivers)

الحرفية §10.3 · طبيعة المنصة الحكومية (WCAP/الوصولية سيادية) · RTL (FE-010) · §24 (لا أدوات).

## البدائل (Alternatives)

1. **تثبيت axe/Lighthouse الآن** — مرفوض: §24 — الأدوات ببوابة §9.3 مع قرار الاختبار.
2. **WCAG AAA فوراً** — مرفوض جزئياً: الحسم بالمعيار الحكومي المعتمد مستقبلاً — المبدأ الست قواعد التصميم.
3. **تجاهل الوصولية** — مرفوض: حرفية §10.3 + قواعد design-system الحرفية.

## القرار المقترح (Proposed Decision)

الستة §10.3 **قواعد التصميم الملزمة** لكل مكوّن مستقبلي (design-system Accessibility Rules + Semantic HTML + ثنائية الاتجاه RTL/LTR) — ومعيار المطابقة الرقمي (WCAG مستوى حكومي) يُحسم بقرار معتمد — والتحقق الآلي (axe/Lighthouse) بقرار الاختبار بعد الاعتماد — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md) (§10.3) + [FE-013](../engineering/development-environment/frontend/testing-environment-specification.md).

## العواقب (Consequences)

إيجابية: وصولية قاعدة تصميم لا إضافة متأخرة. سلبية: التحقق الآلي معلق بقراري المعيار والاختبار.

## المخاطر (Risks)

RTL Inconsistency (High) — الحرفية الفاصلة FE-010 مقترنة بالوصولية.

## الأثر الأمني (Security Impact)

لا أثر مباشر — الفحوص تمر ببوابات السياسات.

## الأثر التشغيلي (Operational Impact)

Accessibility Inspection (§14) جزء فحص المتصفح المرشح.

## الأثر على الاختبار (Testing Impact)

Accessibility Testing طبقة معلنة — أدواتها بقرار هذا المعيار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md).
