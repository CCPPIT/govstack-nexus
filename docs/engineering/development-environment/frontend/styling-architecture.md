# معمارية التنسيق Tailwind CSS (Styling Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية التنسيق Tailwind v4 ونظام التصميم |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية التنسيق (§10): الثمانية المطلوب تحديدها (§10.1) ودمج نظام التصميم (§10.2) والوصولية (§10.3) — **"يجب ألا تتحول ملفات Tailwind إلى مصدر عشوائي لتعريف الألوان والمسافات"** (حرفياً).

## النطاق

التصميم — **بلا إنشاء Design System فعلي أو تعديل configs** (§24 حرفياً) — والقائم: نظام رموز مركزي حي.

## التفاصيل التقنية

### ما يجب تحديده (§10.1 حرفياً — الثمانية بالأدلة)

| البند | الدليل الفعلي |
|---|---|
| Global Styling Strategy | styles/globals.css — Tailwind v4 CSS-first (@import "tailwindcss") |
| Design Tokens | **@theme برموز مطابقة حرفياً لـ@nexus/design-system** (colors/breakpoints/shadows/typography/themes قائمة) |
| Responsive Breakpoints | design-system/breakpoints.ts قائمة |
| Typography | design-system/typography.ts قائمة |
| Color System | design-system/colors.ts (primary #0b5fff · accent #00b878 · dark) |
| Dark Mode Strategy | design-system/themes.ts قائمة — الاستراتيجية النهائية بقرار (ADR-1139) |
| Component Styling | @nexus/ui + @source لمسح مصادرها بglobals.css (ضمان ترجمة أصناف المكتبة) |
| RTL Support | **ضمن i18n القائمة** (ar الافتراضية) — التخطيط الثنائي الاتجاه بFE-010 |

### دمج نظام التصميم (§10.2 حرفياً — الخمسية بالأدلة)

1. **Centralized Design Tokens** ✓ — الرموز مصدرها @nexus/design-system حصراً ("الرموز هنا مشتقة حصراً من @nexus/design-system" — globals.css حرفياً).
2. **Consistent Spacing Scale** — رموز المسافات بالحزمة (توسعة مستقبلية بقرار).
3. **Consistent Typography Scale** — typography.ts قائمة.
4. **Semantic Color Tokens** — ألوان دلالية ب@theme (primary/accent).
5. **Reusable Component Variants** — @nexus/ui مكونات قابلة لإعادة الاستخدام (توسعة بقرار).

### الوصولية (§10.3 حرفياً — الستة)

Keyboard Navigation · Focus Visibility · Color Contrast · Screen Reader Support · Accessible Form Labels · Semantic HTML — وصولية قواعد التصميم بمستندات سابقة (docs/architecture/) — والاختبار الآلي للوصولية مرشح (ADR-1350 — أدوات غير مثبتة).

## الاعتماديات

[ADR-1136 إصدار Tailwind](../../../decisions/ADR-1136-tailwind-css-version.md) · [ADR-1139 استراتيجية نظام التصميم](../../../decisions/ADR-1139-design-system-strategy.md) · [packages/design-system](../../../../packages/design-system/) · [FE-008 الحزم المشتركة](shared-packages-specification.md).

## معايير القبول

- **AC-06**: Styling Strategy is Documented — الثمانية والخمسية والوصولية أعلاه.
- postcss.config.mjs وglobals.css وdesign-system كما هي (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-010 التعريب](internationalization-specification.md) (RTL).
