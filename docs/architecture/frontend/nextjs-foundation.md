# مواصفة أساس تطبيق Next.js (Next.js Application Foundation)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أساس تطبيق Next.js — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-02 |
| **الخرج المرتبط** | FE-002 — Next.js Application Foundation |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذ ومتحقق منه) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

توثيق أساس تطبيق Next.js المنفذ: الإصدارات المتوافقة، إعدادات التطبيق، البنية الفعلية بعد إعادة الهيكلة إلى `[locale]`، والتحقق التشغيلي.

## النطاق

- **يشمل:** apps/web بأكمله من منظور التأسيس (config · layout · middleware · بنية src).
- **لا يشمل:** استراتيجية التوجيه التفصيلية (FE-003).

## التفاصيل التقنية

### 1) الإصدارات وتوافقها (تحقق إلزامي — §3 خطة 10.4)

| التقنية | الإصدار | ملاحظة التوافق |
|---|---|---|
| Next.js | ^15.1.0 (مثبت 15.5.x) | App Router مستقر · يتطلب React 19 ✓ |
| React | ^19.0.0 | Server Components افتراضياً |
| TypeScript | ^5.7.0 | strict كامل من typescript-config/base.json |
| Tailwind CSS | ^4.x (جديد) | PostCSS plugin — متوافق مع Next 15 وNode 20 ✓ |
| Node / pnpm | 20.x / 9.15.9 | engines صارمة عبر .npmrc |

### 2) البنية الفعلية بعد هذه المرحلة

```
apps/web/
├── public/ · next.config.mjs · postcss.config.mjs · tsconfig.json · package.json
├── src/
│   ├── middleware.ts            # كشف اللغة وتحويل المسارات (جديد)
│   ├── app/
│   │   ├── [locale]/            # القطعة اللغوية الديناميكية (ar|en) — الجذر الجديد
│   │   │   ├── layout.tsx       # التخطيط الجذري: html lang/dir حسب اللغة
│   │   │   ├── error.tsx        # حد خطأ React (Error Boundary) مع localized
│   │   │   ├── not-found.tsx    # صفحة 404 معربة/معربة إنجليزياً
│   │   │   ├── (public)/ · (government)/ · (provider)/
│   │   │   ├── (architect)/ · (admin)/ · (governance)/   # البوابات الست
│   │   ├── globals.css عبر styles/ · لا root layout في app/ مباشرة
│   ├── pages/ · widgets/ · features/ · entities/ · processes/ · shared/ · styles/
│   └── shared/api/api-client.ts # مؤسسة عميل الـ API (جديد)
```

**تسوية C-08:** خطة 10.4 (§4) تعرض بنية مستهدفة بـ `[locale]` مقابل بنية قائمة بلا قطعة لغوية → المعالجة: **إعادة هيكلة كاملة** إلى `[locale]` مع الحفاظ على نمط باريلات `.ts` لطبقة pages (حل تعارض Pages Router الموثق).

### 3) next.config.mjs — الإعدادات المؤثرة

`reactStrictMode` · `pageExtensions: ["tsx","jsx"]` (حماية باريلات FSD) · `transpilePackages` للحزم الخمس المصدَّرة كمصدر · **جديد:** `headers()` لرؤوس الأمان الأساسية (FE-013 §3).

### 4) التحقق التشغيلي

`pnpm --filter @nexus/web build` ناجح — المسارات الثابتة تُبنى للغتين (6 بوابات × 2 لغة)؛ typecheck نظيف تحت strict الكامل.

## الاعتماديات

- [frontend-architecture.md](frontend-architecture.md) · [../repository/root-configuration-files.md](../repository/root-configuration-files.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-02 + AC-15 | البنية المنفذة والمتحقق منها ببناء ناجح |

## المراجع

1. خطة MVB-PH10.4 (§4، §23).
2. [../repository/repository-decisions.md](../repository/repository-decisions.md) — C-08.
