# ADR-1139: استراتيجية نظام التصميم (Design System Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1139 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§10.2 حرفياً: **"يجب ألا تتحول ملفات Tailwind إلى مصدر عشوائي لتعريف الألوان والمسافات"** + الخمسية (Centralized Tokens · Spacing Scale · Typography Scale · Semantic Colors · Component Variants) — **والفعلي**: @nexus/design-system (colors/typography/breakpoints/shadows/themes) + @theme بglobals.css "مشتقة حصراً من @nexus/design-system" حرفياً — وDark Mode Strategy بthemes.ts قائمة بلا قرار نهائي.

## بيان المشكلة (Problem)

أي استراتيجية نظام تصميم تُعتمد وكيف تُحكم الرموز والوضع الداكن؟

## محددات القرار (Decision Drivers)

الخمسية الحرفية · القائم المركزي · RTL (FE-010) · §24 (لا Design System فعلي جديد — ما القائم يوثق كما هو).

## البدائل (Alternatives)

1. **رموز مباشرة بglobals.css خارج الحزمة** — مرفوض: الحرفية §10.2 صريحة.
2. **مكتبة رموز خارجية** — مرفوض: بلا حاجة مثبتة والقائم كافٍ.
3. **تفعيل Dark Mode الآن** — مرفوض: قرار استراتيجية العرض بقرار مستقبلي (themes.ts أساسه قائم).

## القرار المقترح (Proposed Decision)

استراتيجية نظام التصميم المركزي المطبَّق: @nexus/design-system مصدر الرموز الوحيد → @theme mapping بglobals.css → استهلاك عبر @nexus/ui والطبقات — الخمسية معيار الالتزام — Dark Mode/التباين التوسعي بقرار لاحق — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md).

## العواقب (Consequences)

إيجابية: "مصدر عشوائي" منفوخ البنية — التوثيق يثبت المركزية. سلبية: القياس/التوسعة الرقمية للرموز بقرارات اعتماد لاحقة.

## المخاطر (Risks)

Inconsistent UI (High) — المعالج الحرفي (§23: Design System) قائم فعلاً.

## الأثر الأمني (Security Impact)

لا أثر مباشر — Accessible Contrast ضمن قواعد الوصولية (§10.3).

## الأثر التشغيلي (Operational Impact)

تغيير رمز واحد بالحزمة ينتشر موحداً.

## الأثر على الاختبار (Testing Impact)

7 اختبارات design-system حية — Visual Regression مرشح بADR-1345.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md).
