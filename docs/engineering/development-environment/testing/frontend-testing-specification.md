# مواصفة اختبار الواجهة — Frontend Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار الواجهة (D-111203 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111203 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق معمارية اختبار Next.js/React (§5) — بالحرفية: **"الأدوات المذكورة مرشحة للتقييم، ويجب التحقق من توافقها مع إصدارات المشروع الفعلية"** — بجرد فعلي للمنظومة الحية.

## النطاق

المكدس · الوحدات · المكونات · E2E.

## التفاصيل التقنية

### 1) المكدس (§5.1 — بالجرد الفعلي)

TypeScript (Compile-Time Validation — منفذ strict فعلاً) · **Vitest (Unit and Component Test Runner — منفذ فعلاً**: root devDep + test scripts بالحزم) · React Testing Library · Playwright · MSW · axe-core — الأربعة الأخيرة **غير مثبتة** (فحص آلي — بقرارات ADR-111202/111203/111204/111214) — والحرفية: **"الأدوات المذكورة مرشحة للتقييم، ويجب التحقق من توافقها مع إصدارات المشروع الفعلية"**.

### 2) اختبارات الوحدة (§5.2) بالجسد الحي

المطلوب (Utility Functions · Formatting · Validation Rules · UI Helpers · State Transformations · Data Mapping · Pure Functions) — **والجسد الحي المنفذ**: 3 ملفات vitest بحزم @nexus — `packages/utilities/tests/utilities.test.ts` (cn · **isRtlLocale** · slugify — "وظائف نقية: لا DOM ولا شبكة — تشغيل عبر vitest (pnpm test)") · `packages/design-system/tests/tokens.test.ts` · `packages/i18n/tests/i18n.test.ts` — والقاعدة الحرفية: "استيراد الـ Public API الرسمي للحزمة حصراً" — ومثال §5.2 التعليمي — بالحرفية: **"هذا مثال تعليمي فقط، وليس اختباراً فعلياً لمنطق معتمد في المشروع"**.

### 3) اختبار المكونات (§5.3)

الأمثلة الثمانية (Login Form · Provider Registration · Building Block Card · Search Filters · Compliance Status Badge · Submission Review Panel · Approval Dialog · Navigation) والتركيز الثماني (Rendering · User Interactions · Validation · Loading States · Error States · Empty States · Accessibility · Permission-Based Visibility) — والجسد: **صفر ملفات اختبار مكونات** (بلا RTL — بقرار ADR-111203 — §27: كتابة اختبارات وتثبيت أدوات محظور).

### 4) اختبار E2E (§5.4 و§14)

Playwright المرشح الرئيسي — السبعة (User Login · Provider Registration · Product Submission · Catalog Search · Compliance Review · Approval Workflow · Unauthorized Access) — والقاعدة: **"يجب استخدام Test Accounts وبيانات اختبار، وعدم استخدام حسابات Production"** — والجسد: Playwright غير مثبت (بقرار ADR-111204) — والرحلات العشر (E2E-001..010) بالمواصفة D-111210.

### 5) الوصولية والتعريب (§15 — AC-14) والجسد الحي RTL

الوصولية السبعة (Keyboard Navigation · Semantic HTML · Accessible Labels · Focus Management · Color Contrast · Screen Reader Compatibility · Form Error Announcements) — وحرفية axe-core: **"يمكن تقييم axe-core ضمن الاختبارات الآلية، مع ضرورة إجراء مراجعات يدوية أيضاً"** (القرار ADR-111214 — الآلي واليدوي معاً) — والتعريب التسعة (English Rendering · Arabic Rendering · RTL Layout · Mixed Direction Text · Date Formatting · Number Formatting · Currency Formatting where applicable · Long Translated Labels · Font and Layout Compatibility) — والحرفية الحاكمة: **"يجب عدم افتراض أن نجاح العرض بالإنجليزية يعني نجاح واجهة RTL"** — **والجسد الحي المنفذ RTL**: حزمة @nexus/i18n بconfig/locales.ts + messages/dictionaries.ts + **utilities/direction.ts** (الاتجاه الفعلي) + اختبار `isRtlLocale` حي بutilities (WS-009 — ضمن vitest الحي) — والاختبار الآلي الكامل للتخطيطات (Playwright visual) بقرار ADR-111204.

## الاعتماديات

[backend-testing-specification.md](backend-testing-specification.md) — D-111204 · [../frontend/environment-variables-policy.md](../frontend/environment-variables-policy.md) — FE-011 · قرارات ADR-111202/111203/111204/111214.

## معايير القبول

AC-03 (تحديد استراتيجية Frontend Testing) — المكدس والوحدات الحية والمكونات بالحرفية.

## المراجع

- [../../../../packages/utilities/tests/utilities.test.ts](../../../../packages/utilities/tests/utilities.test.ts) — الحي · [../dependencies/internal-package-governance.md](../dependencies/internal-package-governance.md) — DEP-014 · قرارات ADR-111202..111204.
