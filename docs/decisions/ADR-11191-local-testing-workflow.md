# ADR-11191: سير عمل الاختبار المحلي (Local Testing Workflow)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11191 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§11.1 الحرفية: **"يجب أن تكون الاختبارات جزءاً من Development Workflow، وليس نشاطاً منفصلاً"** — و§11.2 الثماني والحرفية: **"يجب عدم تشغيل جميع الاختبارات الثقيلة في كل تعديل صغير دون مراعاة سرعة دورة التطوير"** — والجسد: Makefile (lint → typecheck → test · format:check بوابة CI) + 22 حية + vitest — والفصل الحاسم (:memory:+EAGER) — و§24.

## بيان المشكلة (Problem)

أي سير اختبار محلي تُعتمد بموازنة السرعة والشمول؟

## محددات القرار (Decision Drivers)

الحرفيتان (جزء من السير · السرعة قبل الشمول) · الجسد القائم (بوابة format:check حرفياً) · Dependency Drift (High — Lockfiles) · §24.

## البدائل (Options)

1. **كل الاختبارات الثمانية عند كل تعديل** — مرفوض: الحرفية صريحة بالمنع.
2. **اختبارات بلا بوابة جودة** — مرفوض: يخالف "جزءاً من Development Workflow" والتسلسل.
3. **Integration بحاويات افتراضياً** — مرفوض: يقلب الفصل الحاسم — بقرار مستقل.

## القرار المقترح (Proposed Decision)

سير **التدرج-السياقي**: تعديل صغير → Unit + Quality (الجسد الحي: lint/typecheck/test/format:check) · قبل الالتزام → الفئات المطلوبة للمجال · بوابة CI → Unit + Layers + format:check (القائم) — والفئات الثمانية خريطة توسع بقرارات (Integration الحاوياتي بقرار مستقل يعدّل العزل المعتمد) — والسرعة معيار حاكم — التفصيل: [LDW-007](../engineering/development-environment/workflow/testing-workflow-design.md).

## العواقب (Consequences)

إيجابية: دورة سريعة بلا تكاليف زائفة — الجسد معتمد نمطاً. سلبية: بلا E2E/Integration آلياً الآن — بقراراتها.

## المخاطر (Risks)

Dependency Drift (High — §23) — Lockfiles (القائمة + تقييم pip) تعالج.

## الأثر الأمني (Security Impact)

Security Validation ضمن المسؤوليات الثمانية — الحزمة العازلة تقلل السطح.

## الأثر التشغيلي (Operational Impact)

أوامر الاختبار القائمة تعمل — بلا سكربت test.ps1 جديد (§24).

## الأثر على الاختبار (Testing Impact)

هذا القرار هو الحاكم — الحزمة الحية (22) شاهده.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-007](../engineering/development-environment/workflow/testing-workflow-design.md).
