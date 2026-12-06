# مواصفة اختبارات المستخدم — E2E Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبارات E2E والوصولية والتعريب (D-111210 — §14 و§15) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111210 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق اختبار رحلات المستخدم الحرجة (§14) والوصولية والتعريب (§15) — بالحرفية: **"يجب عدم افتراض أن نجاح العرض بالإنجليزية يعني نجاح واجهة RTL"** — بجرد فعلي.

## النطاق

الرحلات العشر · الموثوقية الثمانية · الوصولية · التعريب.

## التفاصيل التقنية

### 1) الرحلات الحرجة (§14.1 — E2E-001..010)

User Registration and Login · Organization Registration · Provider Onboarding · Building Block Discovery · Product Submission · Compliance Assessment · Reviewer Requests Changes · Product Approval · Catalog Publication · Public Product Discovery — والحرفية: **"يتم اختيار السيناريوهات النهائية وفق نطاق MVP المعتمد"** — والجسد: صفر E2E (Playwright غير مثبت — بقرار ADR-111204 — §27).

### 2) موثوقية E2E (§14.2 — الثمانية)

Stable Selectors · Deterministic Test Data · Isolated Test Accounts · Explicit Wait Conditions · Minimal Shared State · Screenshot on Failure · Trace Collection · Controlled Retry Policy — والحرفية الحاكمة: **"يجب عدم استخدام Arbitrary Sleeps كحل افتراضي لمشكلات التزامن"** — معيار إلزامي لأي إطار E2E يُعتمد.

### 3) الوصولية (§15.1 — السبعة)

Keyboard Navigation · Semantic HTML · Accessible Labels · Focus Management · Color Contrast · Screen Reader Compatibility · Form Error Announcements — والحرفية: **"يمكن تقييم axe-core ضمن الاختبارات الآلية، مع ضرورة إجراء مراجعات يدوية أيضاً"** — والقرار: ADR-111214 (axe-core مرشح — المراجعة اليدوية إلزامية موازية لا بديلة).

### 4) التعريب (§15.2 — التسعة) والجسد الحي RTL

English Rendering · Arabic Rendering · RTL Layout · Mixed Direction Text · Date Formatting · Number Formatting · Currency Formatting where applicable · Long Translated Labels · Font and Layout Compatibility — والحرفية الحاكمة: **"يجب عدم افتراض أن نجاح العرض بالإنجليزية يعني نجاح واجهة RTL"** — **والجسد الحي المنفذ**: حزمة @nexus/i18n بconfig/locales.ts + messages/dictionaries.ts + **utilities/direction.ts** (اتجاه RTL فعلياً) + اختبار `isRtlLocale` حي بutilities (WS-009 — ضمن vitest الحي) — والاختبار الآلي الكامل للتخطيطات (Playwright visual) بقرار.

## الاعتماديات

[frontend-testing-specification.md](frontend-testing-specification.md) — D-111203 · [../../../../packages/i18n/](../../../../packages/i18n/) — RTL الحي · [../quality/static-analysis-strategy.md](../quality/static-analysis-strategy.md) — سلف الحزم · قرارات ADR-111204/111214.

## معايير القبول

AC-13 (تحديد E2E Critical Journeys) — العشر بالحرفية · AC-14 (تحديد Accessibility & i18n Testing) — السبعة والتسعة والجسد الحي.

## المراجع

- [../../../../packages/i18n/src/utilities/direction.ts](../../../../packages/i18n/src/utilities/direction.ts) — RTL الحي · [phase-readiness-report.md](phase-readiness-report.md) — Excessive E2E (§26) · قرارات ADR-111204/111214.
