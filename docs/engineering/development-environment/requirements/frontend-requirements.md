# متطلبات تطوير الواجهة الأمامية (Frontend Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات تطوير الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد المتطلبات الوظيفية الواجهية (§6 — FR-FE-001..010) ومتطلبات الأدوات (§6.2) — **"الأدوات النهائية والإصدارات تحتاج Compatibility Audit"** (حرفياً).

## النطاق

المتطلبات العشرة بمقابلة الأدلة الفعلية والفجوات — بلا اعتمادية جديدة ولا أداة جديدة (§26 حرفياً).

## التفاصيل التقنية

### المتطلبات الوظيفية (§6.1 حرفياً — FR-FE-001..010)

| المعرف | المتطلب الحرفي | الدليل الفعلي / الحالة |
|---|---|---|
| FR-FE-001 | يجب تشغيل Next.js Development Server | dev = turbo run dev (package.json) — قائم |
| FR-FE-002 | يجب دعم TypeScript | ts ^5.7 + tsconfig.json + typecheck — قائم |
| FR-FE-003 | يجب دعم React | react ^19 — قائم |
| FR-FE-004 | يجب دعم Arabic RTL | packages/i18n locales/**ar** — قائم |
| FR-FE-005 | يجب دعم English LTR | packages/i18n locales/**en** — قائم |
| FR-FE-006 | يجب دعم API Integration | packages/api-client + العقد api-v1.yaml — قائم |
| FR-FE-007 | يجب دعم Component Testing | vitest حي — **22 اختباراً** (design-system 7 · utilities 6 · i18n 9) |
| FR-FE-008 | يجب دعم E2E Testing | tests/e2e معلن هيكلياً — **فجوة مسجلة** (لا إطار مثبت — Playwright مرشح غير معتمد) |
| FR-FE-009 | يجب دعم Production Build Validation | build = turbo run build — **Compiled successfully (تشغيل حي)** |
| FR-FE-010 | يجب دعم Design System Development | packages/design-system بحزمة واختباراتها — قائم |

### متطلبات الأدوات (§6.2 حرفياً — ثمانية)

Node.js Runtime (≥20.11 engines) · pnpm (9.15.9 packageManager) · Turborepo (^2.3.3) · Next.js (^15.1) · TypeScript (^5.7) · ESLint (eslint.config.mjs + packages/eslint-config — قائم) · Prettier (^3.4.2 — format:check حي) · Frontend Testing Framework (vitest قائم — Playwright مرشح §3.1 المرحلة 11 بلا اعتماد) — **والأدوات النهائية والإصدارات تحتاج Compatibility Audit** (حرفياً).

### قواعد العزل المرتبطة

قواعد العزل الست (§6.3 DEA-003) قاهرة: pnpm إدارة الحزم · لا Django modules بالواجهة · التواصل عبر APIs · العقد المرجع المشترك · لا أسرار Backend بالمتصفح · لا State Management جديدة بلا حاجة فعلية.

## الاعتماديات

[بيئة الواجهة DEA-003](../frontend-environment-specification.md) · [ADR-11104 استراتيجية التشغيل](../../../decisions/ADR-11104-frontend-runtime-strategy.md) · [DERA-011 الاختبار](testing-requirements.md) (TR-006/007).

## معايير القبول

- **AC-04**: توثيق Frontend Requirements — العشرة والأدوات الثمانية أعلاه.
- الفجوة الوحيدة المسجلة: E2E (بلا إطار معتمد) — لا إضافة أدوات الآن (§26).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md) (إطار E2E).
