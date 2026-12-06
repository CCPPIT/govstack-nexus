# مواصفة مؤسسة اختبارات الواجهة (Frontend Testing Foundation)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة مؤسسة اختبارات الواجهة الأمامية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-16 |
| **الخرج المرتبط** | FE-016 — Frontend Testing Foundation |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذ جزئياً) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

تثبيت منظومة اختبارات الواجهة: الأدوات الخمس، الفئات الثمانية، وما المنفذ فعلياً في هذه المرحلة وما مؤجل بسجلات.

## النطاق

- **يشمل:** مصفوفة الأدوات والفئات، الاختبارات المنفذة، بوابات CI.
- **لا يشمل:** اختبارات E2E/مكونات فعلية (D-12/D-17 — مؤجلة بسجلات).

## التفاصيل التقنية

### 1) مصفوفة الفئات الثمانية (§19)

| الفئة | الحالة | الآلية |
|---|---|---|
| Unit Tests | ✅ | vitest: utilities (6) · i18n (قواميس/اتساق/اتجاهات) · design-system (رموز/تباين) |
| Component Tests | ⏳ D-12 | @testing-library عند اعتماده بسجل |
| Integration Tests | ⏳ | مع أول تكامل حزم فعلي |
| Accessibility Tests | ✅ جزئي | تباين آلي؛ axe مؤجل D-12 |
| Routing Tests | ✅ جزئي | التحقق اللغوي في layout + middleware موثق؛ E2E لاحقاً |
| RTL/LTR Tests | ✅ | اتجاهات القواميس + بناء ثنائي اللغة |
| API Integration Tests | ⏳ | مع أول استدعاء فعلي (10.5+) |
| End-to-End Tests | ⏳ D-17 | Playwright — سجل اعتماد عند أول تدفق حقيقي |

### 2) الأدوات الخمس وحالتها

Vitest ✅ (D-11 معالج) · React Testing Library ⏳ D-12 · Playwright ⏳ D-17 · ESLint ✅ · TypeScript type validation ✅.

### 3) بوابات التنفيذ

`pnpm test` (turbo run test) في CI + فاحص حدود الطبقات (validate-frontend-layers.py) + فاحص حدود الحزم (WS-005) — **لا يكفي اختبار الواجهة وحده للتحقق المعماري** (قاعدة 10.3 الصريحة).

## الاعتماديات

- [../workspace/testing-strategy.md](../workspace/testing-strategy.md) · [../repository/dependency-policy.md](../repository/dependency-policy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-16 | المصفوفة + الاختبارات المنفذة الناجحة عبر CI |

## المراجع

1. خطة MVB-PH10.4 (§19).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
