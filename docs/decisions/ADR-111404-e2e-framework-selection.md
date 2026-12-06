# ADR-111404: اختيار إطار E2E للأتمتة (E2E Framework Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111404 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§5.1: **Playwright مرشح (Browser E2E Testing)** — والرحلات E2E-001..012 (§9.2) والاستراتيجية الخماسية (§9.3) والحرفية: **"لا يلزم تشغيل جميع اختبارات E2E الثقيلة مع كل تغيير إذا كان ذلك سيؤدي إلى إبطاء التطوير بصورة غير مبررة"** — والجسد: tests/e2e README placeholder وPlaywright غير مثبت (§26: تثبيت Playwright وتنفيذ E2E محظوران).

## بيان المشكلة (Problem)

أي إطار E2E يُعتمد بقرار الأتمتة؟

## محددات القرار (Decision Drivers)

المرشح المعلن (Playwright) · الاستراتيجية الخماسية · الحرفية الحاكمة (لا ثقل بلا مبرر) · سلف ADR-111204 · §26.

## البدائل (Options)

1. **Playwright الآن** — مرفوض: §26 (التثبيت والتنفيذ محظوران) — بقرار بعد البوابة.
2. **Cypress بدله** — مرفوض: سلف "المرشح الرئيسي" (ADR-111204) — والTrace Collection من الثمانية.
3. **E2E كامل لكل تغيير** — مرفوض: الحرفية صريحة ("لا يلزم تشغيل جميع... بصورة غير مبررة") — التقييل قيد.

## القرار المقترح (Proposed Decision)

اعتماد **Playwright** إطاراً للأتمتة E2E بقرار معتمد بعد البوابة (المرشح حرفياً) — بالخماسية (Smoke · Critical · Regression · Cross-Browser · Accessibility) — والتقييل المحدد (Authentication · Authorization · Workflows · Publishing تطلب الكامل — §9.3 حرفياً) — والرحلات الاثنتا عشرة مرجعها (متسقة مع ADR-111204 السلفي — بلا flip) — التفصيل: [D-111407](../engineering/development-environment/testing/automation/e2e-testing-strategy.md).

## العواقب (Consequences)

إيجابية: مسار E2E موثق — لا تضخم. سلبية: بلا E2E — الفجوة بقرارها المعلق.

## المخاطر (Risks)

Unmaintainable E2E Tests (§25) — "Critical Journey Focus" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Unauthorized Access بنود — ولا حسابات Production (سلفاً).

## الأثر التشغيلي (Operational Impact)

Stage 10 (Should — لا Must) نمط التوازن.

## الأثر على الاختبار (Testing Impact)

Shard 5 (E2E — D-111413) — الهرم يحفظ الأقل عدداً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111407](../engineering/development-environment/testing/automation/e2e-testing-strategy.md).
