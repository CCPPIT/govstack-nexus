# مواصفة هندسة الكشف — Detection Engineering Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | هندسة الكشف (D-111907 — §10.1 و§10.3) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111907 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق تصميم قواعد ومنهجيات اكتشاف التهديدات — بجرد فعلي.

## النطاق

مكونات القاعدة الحادية عشرية · دورة الحياة الثمانية · الحرفية.

## التفاصيل التقنية

### 1) مكونات Detection Rule (§10.1 — الحادية عشرية)

Rule ID · Rule Name · Threat Scenario · Data Sources · Detection Logic · Severity · Confidence · False Positive Considerations · Response Recommendation · Owner · Version — والقواعد DET-001..012 بالكتالوج (D-111908).

### 2) دورة الحياة (§10.3 — الثمانية)

Threat Scenario → Detection Design → Rule Implementation → Testing → False Positive Tuning → Approval → Deployment → Continuous Review — **متسقة حرفياً مع سلاسل السلف (الدورة السبعية للثغرات D-111715 والبوابات — والتصعيد بالبوابة الخامسة §37 — لا flip — الإطارات متكاملة موثقة)** — والسيناريوهات ST-001..015 السلفية (D-111801) مصدر Threat Scenarios.

### 3) الجسد والحرفية

**"هذه قواعد مقترحة تحتاج إلى ضبطها واختبارها على بيانات واقعية مناسبة"** — **والجسد الحي**: صفر قواعد منفذة (لا SIEM ولا Detection Engine — فحص آلي — Detection Rules: NOT IMPLEMENTED ختامياً) — والقواعد التصورية إطار Gate 4 (Detection Engineering Review) — والضبط بالبيانات الواقعية بعد جمع السجلات المعتمد (Gate 1 وGate 2 — §31).

## الاعتماديات

[security-event-taxonomy.md](security-event-taxonomy.md) — D-111904 · [detection-rules-catalog.md](detection-rules-catalog.md) — D-111908 · قرار ADR-111909.

## معايير القبول

AC-08 (توثيق Detection Engineering) — المكونات والدورة بالحرفية.

## المراجع

- [../security-testing/security-testing-strategy.md](../security-testing/security-testing-strategy.md) — ST-001..015 سلفاً · [security-alert-management.md](security-alert-management.md) — D-111910 · قرار ADR-111909.
