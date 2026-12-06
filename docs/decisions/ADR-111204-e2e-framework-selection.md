# ADR-111204: اختيار إطار E2E (E2E Framework Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111204 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§5.4: **"يُستخدم Playwright كمرشح رئيسي لاختبار رحلات المستخدم الحرجة"** والسبعة والقاعدة: **"يجب استخدام Test Accounts وبيانات اختبار، وعدم استخدام حسابات Production"** — و§14.2 الموثوقية الثمانية والحرفية: **"يجب عدم استخدام Arbitrary Sleeps كحل افتراضي لمشكلات التزامن"** — والجسد: **Playwright غير مثبت** (فحص آلي — §27: تثبيت Playwright محظور) — والرحلات العشر (E2E-001..010).

## بيان المشكلة (Problem)

أي إطار E2E يُعتمد ومتى؟

## محددات القرار (Decision Drivers)

المرشح الرئيسي (Playwright حرفياً) · الموثوقية الثمانية · §26 Excessive E2E · الجسد (صفر) · §27.

## البدائل (Options)

1. **Playwright الآن** — مرفوض: §27 (التثبيت محظور) — بقرار بعد البوابة.
2. **Cypress بدله** — مرفوض: "Playwright كمرشح رئيسي" حرفياً — والTrace Collection من الثمانية.
3. **E2E مكثف لكل تغيير** — مرفوض: §26 Excessive E2E + الهرم (الأقل عدداً).

## القرار المقترح (Proposed Decision)

اعتماد **Playwright** إطاراً E2E بقرار معتمد بعد البوابة (المرشح الرئيسي حرفياً) — للمسار الحرج حصراً (Critical journeys بالPR وBroader بالScheduled — §17.2) — والثمانية الموثوقية شروطه (Stable Selectors · Explicit Waits · Trace · Screenshot — لا Arbitrary Sleeps) — وTest Accounts وبيانات اختبار حصراً (لا Production) — والرحلات العشر تختار وفق MVP — التفصيل: [D-111210](../engineering/development-environment/testing/e2e-testing-specification.md).

## العواقب (Consequences)

إيجابية: مسار E2E مضبوط بموثوقيته — لا تضخم. سلبية: بلا E2E — الفجوة بقرارها المعلق.

## المخاطر (Risks)

Excessive E2E Tests (§26) — "إعطاء الأولوية للرحلات الحرجة" تعالج.

## الأثر الأمني (Security Impact)

Unauthorized Access بنود E2E (منع الوصول غير المصرح) — ولا حسابات Production.

## الأثر التشغيلي (Operational Impact)

بلا أعباء CI قبل القرار — Critical journeys فقط بالPR.

## الأثر على الاختبار (Testing Impact)

L7 طبقة مستقبلية — أعلى الهرم (الأقل عدداً).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111210](../engineering/development-environment/testing/e2e-testing-specification.md).
