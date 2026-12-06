# ADR-1137: معمارية مجلدات الواجهة (Frontend Folder Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1137 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§7.1 الهيكل المستهدف (FSD) — **والفعلي مطبَّق**: app/features/entities/widgets/shared/processes/styles + بوابات سبع + middleware — و§7.2 الحرفية: **"يجب مراجعة ملاءمة Feature-Sliced Design مع حدود Bounded Contexts الخاصة بالمشروع قبل اعتمادها"** — والمراجعة القائمة: التطابق البنيوي مع adr-0004 موثق (fsd-structure القديم).

## بيان المشكلة (Problem)

أي معمارية مجلدات تُعتمد رسمياً وكيف تُحكم حدود طبقاتها؟

## محددات القرار (Decision Drivers)

التنفيذ الفعلي FSD · Bounded Contexts (adr-0004) · §24 (لا مجلدات جديدة) · REP-002 البوابات.

## البدائل (Alternatives)

1. **Atomic Design** — مرفوض جزئياً: أقل مطابقة لحدود السياقات الخلفية.
2. **تنظيم حر لكل مطور** — مرفوض: يهدم Consistent وScalable.
3. **إعادة هيكلة لمطابقة §7.1 حرفياً** — مرفوض: §24 والفعلي مطابق تقريباً أصلاً.

## القرار المقترح (Proposed Decision)

**Feature-Sliced Design** معمارية المجلدات المقترحة-المنفذة — الطبقات الثمانية بمسؤوليات §7.2 الحرفية — الاعتماد الرسمي بعد استكمال مراجعة الملاءمة الموثقة مع Bounded Contexts — الفروق الموثقة (shared/config بدل config · next.config.mjs) تُعالج بقرار لا بإعادة هيكلة — التفصيل: [FE-007](../engineering/development-environment/frontend/workspace-structure.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالتنفيذ الفعلي والمراجعة الجزئية. سلبية: الاعتماد الرسمي معلق باستكمال المراجعة.

## المخاطر (Risks)

انزلاق طبقات FSD (widget يستورد feature مثلاً) — قواعد الحدود تضبطها مستقبلاً.

## الأثر الأمني (Security Impact)

فصل العرض عن المنطق يحد من سطح سطح-العميل الحساس.

## الأثر التشغيلي (Operational Impact)

دلالة الموقع متوقعة لكل مساهم (Developer-Friendly).

## الأثر على الاختبار (Testing Impact)

اختبارات الحزم تعزل طبقاتها — الحدود قابلة للتحقق.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-007](../engineering/development-environment/frontend/workspace-structure.md).
