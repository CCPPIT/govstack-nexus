# مواصفة معمارية Tailwind CSS (Tailwind CSS Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية Tailwind CSS وتكاملها مع Design System — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-07 |
| **الخرج المرتبط** | FE-007 — Tailwind CSS Configuration |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذ — قرار D-13 معالج) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

اعتماد Tailwind CSS 4 كطبقة التنسيق الموحدة وربطها بـ Design Tokens كمصدر وحيد للحقائق البصرية — مع سجل اعتماد كامل (D-13) وتحقق التوافق.

## النطاق

- **يشمل:** التثبيت والتكوين، خرائط Theme Tokens، قواعد الاستخدام الست، دعم RTL.
- **لا يشمل:** ترحيل الودجت القائمة (inline styles) — مسار ترحيل تدريجي موثق.

## التفاصيل التقنية

### 1) سجل اعتماد Tailwind (D-13 — معالج؛ النص الكامل في dependency-policy §5.1)

الإصدار ^4.x (PostCSS plugin `@tailwindcss/postcss`) · البديل: CSS Modules/بقاء inline (رفض: تجزئة التنسيق وتعطيل توحيد Tokens) · التوافق: Next 15 ✓ React 19 ✓ Node 20 ✓ (تحقق فعلي قبل التثبيت وفق §3/§9).

### 2) التكوين المنفذ (Tailwind v4 — CSS-first)

`globals.css`: `@import "tailwindcss"` · `@theme` يعرف رموز المنصة (`--color-primary` · `--color-surface` · `--color-muted` · `--color-border` · `--font-sans` ...) مشتقة من @nexus/design-system · `@source` صريح لمصادر `packages/ui` (ضمان ترجمة أصناف المكتبة في Monorepo) · متغيرات ثيم Light + `[data-theme="dark"]`.

### 3) قواعد الاستخدام الست (§9)

1. عدم تكرار CSS غير الضروري — Preflight يلغي إعادة الضبط اليدوي (حُذف الـ reset القديم).
2. تجنب Arbitrary Values عند وجود Token — الرموز معرفة في @theme؛ الاستثناء بحاجة مراجعة.
3. عدم وضع Business Logic داخل Styling — التنسيق إعلاني حصراً.
4. توحيد Breakpoints — sm/md/lg/xl من breakpoints.ts = افتراضيات Tailwind v4 (توثيق المطابقة).
5. دعم Accessibility States — focus-visible/aria في المكونات الأصلية.
6. اختبار RTL Layouts — variants مدمجة rtl:/ltr: + اختبارات الاتجاه (FE-009).

### 4) مسار الترحيل التدريجي

الودجت القائمة (inline styles من Tokens) تعمل كما هي؛ أي **تعديل/إضافة** على ودجت تمر بترحيله إلى أصناف Tailwind — بلا إعادة كتابة جماعية بلا داعٍ (قاعدة §16 خطة 10.3: لا إعادة دون فحص وتوثيق).

## الاعتماديات

- [design-system-foundation.md](design-system-foundation.md) · [nextjs-foundation.md](nextjs-foundation.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-01 (Tailwind) + AC-15 | سجل الاعتماد + التكوين المنفذ ببناء ناجح |

## المراجع

1. خطة MVB-PH10.4 (§9).
2. [../../repository/dependency-policy.md](../../repository/dependency-policy.md) §5.1.
