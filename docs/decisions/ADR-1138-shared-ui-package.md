# ADR-1138: حزمة UI المشتركة (Shared UI Package)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1138 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§7.3: packages/ui مسؤول عن Buttons · Inputs · Dialogs · Tables · Dropdowns · Navigation Components — **والقائمة فعلاً**: @nexus/ui (workspace:*) بمصدر TS مصدَّر عبر transpilePackages + 7 اختبارات vitest حية + مسحها ب@source بglobals.css — و§24: Creating UI Components محظور (لا مكوّنات جديدة الآن).

## بيان المشكلة (Problem)

كيف تُحكم حزمة UI واحدة عبر البوابات السبع دون تكرار؟

## محددات القرار (Decision Drivers)

الحزمة القائمة · @nexus/design-system الرموز · §24 · "Inconsistent UI — High" (§23).

## البدائل (Alternatives)

1. **مكتبة خارجية (MUI/Ant)** — مرفوض: بلا حاجة مثبتة وتباين الهوية.
2. **مكونات لكل بوابة** — مرفوض: تكرار يكسر Reproducible.
3. **بناء مكوّنات الآن** — مرفوض: §24 حرفياً.

## القرار المقترح (Proposed Decision)

**@nexus/ui حزمة UI المشتركة الوحيدة** عبر البوابات — بنمط المصدر والترجمة القائم — الأنواع الستة الحرفية (Buttons..Navigation) خريطة التوسعة المستقبلية بقرارات اعتماد لكل مجموعة — التفصيل: [FE-008](../engineering/development-environment/frontend/shared-packages-specification.md).

## العواقب (Consequences)

إيجابية: اتساق واجهة بنيوي واختبارات حية. سلبية: بلا مكوّنات جديدة حتى مراحل التنفيذ المعتمدة.

## المخاطر (Risks)

Inconsistent UI — الحزمة المركزية والرموز المركزية تعالجان.

## الأثر الأمني (Security Impact)

مكونات مدققة مركزياً بدل تكرار ببوابات متفرقة.

## الأثر التشغيلي (Operational Impact)

transpilePackages و@source القائمان يوحدان الترجمة.

## الأثر على الاختبار (Testing Impact)

7 اختبارات حية — طبقة Component Testing تتوسع بقرار ADR-1345.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-008](../engineering/development-environment/frontend/shared-packages-specification.md).
