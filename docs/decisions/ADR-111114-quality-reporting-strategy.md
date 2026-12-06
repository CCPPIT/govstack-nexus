# ADR-111114: استراتيجية تقارير الجودة (Quality Reporting Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111114 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§15 المؤشرات العشرة والحرفية: **"لا ينبغي اعتبار هذه المؤشرات أهدافاً رقمية نهائية قبل بناء Baseline واقعي"** — و"يجب إنشاء Quality Dashboard أو تقارير CI" — والجسد: مقيس فعلاً (Lint 0 · Test Pass Rate 22/22 · أسرار 0) + تقارير الفاحصات النصية (البطارية ×38) — و**لا Dashboard** — و§20: إنشاء Quality Dashboard محظور.

## بيان المشكلة (Problem)

أي استراتيجية تقارير تُعتمد قبل Baseline؟

## محددات القرار (Decision Drivers)

الحرفية (Baseline أولاً) · المؤشرات العشرة (المقيس والمؤجل) · §20 (لا Dashboard) · جسر الفاحصات القائم.

## البدائل (Options)

1. **Dashboard فوري** — مرفوض: §20 (الإنشاء محظور) + الحرفية (Baseline قبل الأهداف الرقمية).
2. **أهداف رقمية جامدة الآن (100% Coverage!)** — مرفوض: الحرفية صريحة — شكلية (§19).
3. **بلا تقارير إطلاقاً** — مرفوض: §15 صريح — والفاحصات القائمة تقارير فعلاً.

## القرار المقترح (Proposed Decision)

استراتيجية **الجسر-ثم-الDashboard**: تقارير الفاحصات النصية القائمة (البطارية ×38 + ci.yml) جسر القياس المعتمد نمطاً (Lint Errors · Test Pass Rate · Secret Findings مقيسة فعلاً) — والBaseline الكامل (بأدوات القرارات المعلقة) يسبق أي أهداف رقمية — والDashboard أو تقارير CI الغنية تُبنى بقرار معتمد بعد Baseline — والمؤشرات اتجاهات (Trend) لا أهداف نهائية — التفصيل: [CQ-012](../engineering/development-environment/quality/quality-metrics-specification.md).

## العواقب (Consequences)

إيجابية: قياس حي فعلاً بلا بنية — الأهداف معاقة بالحرفية. سلبية: بلا واجهة رسومية — الجسر نصي.

## المخاطر (Risks)

أهداف رقمية شكلية (شبيه Arbitrary Thresholds §19) — الحرفية تعالج.

## الأثر الأمني (Security Impact)

Security Findings وSecret Findings بالمؤشرات — الرصد المرئي بعد القرارين.

## الأثر التشغيلي (Operational Impact)

البطارية النصية كما هي — Dashboard بقرار لا عبء.

## الأثر على الاختبار (Testing Impact)

Test Pass Rate مقيس حياً — استمرارها مؤشر جاهزية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-012](../engineering/development-environment/quality/quality-metrics-specification.md).
