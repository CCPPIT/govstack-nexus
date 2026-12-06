# مواصفة معمارية الواجهة الأمامية (Frontend Architecture Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية الواجهة الأمامية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-01 |
| **الخرج المرتبط** | FE-001 — Frontend Architecture Specification |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

تأسيس بنية Frontend احترافية تستوعب منصة GovTech عالمية متعددة الأدوار والبوابات — فصلاً صارماً بين طبقة العرض ومنطق الأعمال، وحدوداً واضحة بين Features وEntities والبنية التحتية المشتركة، دون بناء صفحات تجريبية عشوائية أو واجهات النظام كاملة.

## النطاق

- **يشمل:** المبدأ المعماري العام، تكامل الطبقات مع حزم الـ Workspace، مصفوفة قرار المكدس، والحدود مع Backend.
- **لا يشمل:** تفاصيل كل اختيار (مواصفاتها DOC-02..DOC-16).

## التفاصيل التقنية

### 1) المبدأ المعماري الحاكم

**فصل Presentation عن Business Logic**: طبقات FSD العليا (app/pages/widgets) تركيب عرض حصراً؛ منطق الأعمال المستقبلي في features/entities ومنطق الخادم في Django — والقناة الوحيدة بينهما API Contracts (مواصفة WS-007).

### 2) تكامل الطبقات مع حزم الـ Workspace

| طبقة FSD | الحزم المسموح استيرادها |
|---|---|
| app / pages / widgets | @nexus/ui · @nexus/design-system · @nexus/i18n · @nexus/shared-types |
| features / entities | @nexus/shared-types · @nexus/api-client (عبر العقود) |
| shared | @nexus/utilities · @nexus/i18n · @nexus/api-client · @nexus/shared-types |

الحزم المشتركة لا تعتمد التطبيقات أبداً (فحص آلي — WS-005)، وطبقات FSD تُفحص آلياً عبر `validate-frontend-layers.py`.

### 3) مصفوفة قرار المكدس (AC-01 — المرجع الكامل في FE-002 والسجلات)

| الحالة | الأدوات |
|---|---|
| معتمدة ومثبتة | Next.js 15.1 · React 19 · TypeScript 5.7 · Tailwind CSS 4 · Vitest 3 · ESLint · Prettier · حزم @nexus التسع |
| معتمدة عند أول استخدام فعلي | Zustand · TanStack Query · Zod · React Hook Form · Radix/shadcn · Framer Motion · Playwright |
| قيّمت ومؤجلة | next-intl (النظام الداخلي @nexus/i18n يستوفي متطلبات المرحلة — قرار C-09/D-15) |

المبدأ: لا اعتمادية بلا استخدام فعلي موثق (نفس مبدأ "الإنشاء عند الحاجة" للمجلدات — §4 خطة 10.4).

### 4) الأساسات المعمارية المنفذة في هذه المرحلة

توجيه `[locale]` ثنائي اللغة (ar/en) عبر Route Groups للبوابات الست · Tailwind 4 بطبقة Theme Tokens مشتقة من Design Tokens · Design System ممتد (typography/shadows/breakpoints/light-dark) · Middleware للتوجيه اللغوي · رؤوس أمان أساسية · error/not-found boundaries · فاحص حدود الطبقات.

## الاعتماديات

- [nextjs-foundation.md](nextjs-foundation.md) · [app-router-architecture.md](app-router-architecture.md) · [fsd-structure.md](fsd-structure.md).
- [../workspace/dependency-boundaries.md](../workspace/dependency-boundaries.md) (WS-005) · [../workspace/applications-workspace.md](../workspace/applications-workspace.md) (C-06).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-01 (الجزء المعماري) | مصفوفة قرار المكدس + المبدأ الحاكم + قواعد تكامل الطبقات |

## المراجع

1. خطة MVB-PH10.4 (§1، §2، §3، §23).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
