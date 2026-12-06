# مواصفة أساس نظام التصميم (Design System Foundation)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أساس نظام التصميم الموحد — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-06 |
| **الخرج المرتبط** | FE-006 — Design System Foundation |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

إنشاء نظام تصميم موحد لجميع بوابات المنصة عبر الحزمتين design-system (الرموز) وui (المكونات)، بطبقات Tokens → Primitives → Components → Patterns، ودعم Light/Dark وRTL — **دون إنشاء تصميم بصري نهائي قبل اعتماد الهوية البصرية للمنتج** (قيدة §8 صريحة).

## النطاق

- **يشمل:** طبقات الرموز الموسعة، المكونات الأصلية الجديدة، استراتيجية الثيمات، اختبارات التباين.
- **لا يشمل:** الهوية البصرية النهائية للمنتج (قرار مالك المنتج لاحقاً).

## التفاصيل التقنية

### 1) طبقات نظام التصميم — حالة التنفيذ

| الطبقة | المحتوى | حالة التنفيذ |
|---|---|---|
| Design Tokens | colors · spacing · radii · **typography (مقياس عرض/عناوين/نص)** · **shadows (elevation 3 مستويات)** · **breakpoints (sm/md/lg/xl موحدة مع Tailwind)** | ✅ منفذة |
| Foundations | **themes.ts (خريطة Light/Dark الدلالية)** · borders · layout rules | ✅ أساس منفذ — Dark scaffolded |
| Primitives | Button · Card · Badge + **Input · Label (جديدة — a11y + focus-visible)** | ✅ منفذة |
| Components | Dialogs · Tables · Dropdowns | 📁 عند الحاجة (D-17: Radix أساس التفاعلية) |
| Patterns | Forms · Navigation · Data Display | 📁 مع أول Features فعلية |
| Guidelines | Accessibility and Usage Rules | ✅ FE-014 + README الحزمة |

### 2) استراتيجية Light/Dark

`themes.ts` يعرف خريطة دلالية (background/surface/text/textMuted/border/primary...) لكل ثيم من قيم الرموز؛ **الأساس المنفذ**: متغيرات CSS في globals.css لثيم Light الافتراضي + `[data-theme="dark"]` جاهز بالقيم؛ تفعيل التبديل الفعلي مع أول واجهة إعدادات (وثّق كقرار عرض).

### 3) RTL-Compatible Components

المكونات الأصلية تستخدم خصائص منطقية (px/ms/me/text-align start) لا قيم يسار/يمين حرفية؛ الاختبار: اختبارات اتجاه (FE-009) + بناء ثنائي اللغة.

### 4) اختبارات التباين (A11y as Code)

`packages/design-system/tests/tokens.test.ts`: يحسب نسبة التباين WCAG رياضياً (luminance) ويلزم: text/surface ≥ 4.5 · text/background ≥ 4.5 · textMuted/surface ≥ 4.5 — أي تعديل لون مستقبلاً يكسر الاختبار إن كسر الوصولية.

## الاعتماديات

- [tailwind-architecture.md](tailwind-architecture.md) (استهلاك الرموز في Theme Tokens) · [accessibility-standards.md](accessibility-standards.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-06 | الطبقات المنفذة + المكونات الأصلية الجديدة + اختبارات التباين |

## المراجع

1. خطة MVB-PH10.4 (§8).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
