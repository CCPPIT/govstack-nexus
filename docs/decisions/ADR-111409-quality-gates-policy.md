# ADR-111409: سياسة بوابات الجودة (Quality Gates Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111409 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§12.1 التعريف: **"Quality Gate هي مجموعة شروط يجب اجتيازها قبل السماح بانتقال التغيير إلى المرحلة التالية"** — والمصفوفة QG-001..012 بأفعالها (Block ×10 · **Evaluate** للCoverage · **Block when policy violation** للDependencies) — والجسد: QG-001..004 منفذة فعلاً بci.yml — وسلف QG-01..10 (D-111204 سلفاً — لا flip — تمد بالأفعال والتفصيل).

## بيان المشكلة (Problem)

أي سياسة بوابات تُعتمد فوق الحي؟

## محددات القرار (Decision Drivers)

الأفعال المميزة (Evaluate للCoverage — اتساق Baseline أولاً) · الجسد الحي (001..004 فعلاً) · سلف CQ-008 ("منع تجاوز الفحص دون موافقة مخولة") · §26.

## البدائل (Options)

1. **Coverage Block فوري بنسبة اعتباطية** — مرفوض: QG-010 "Evaluate" حرفياً + سلف Baseline أولاً — لا flip.
2. **بوابات بلا أفعال** — مرفوض: التعريف صريح ("شروط يجب اجتيازها") — البوابة بلا أثر لاشيء.
3. **بلا بوابات** — مرفوض: TA-004 هدف معلن — والجسد يفرضها فعلاً نمطاً.

## القرار المقترح (Proposed Decision)

سياسة **البوابات-الاثنتا-عشرة-الموزونة**: Block للتنسيق والLint والأنواع والوحدات والتكامل والعقود وE2E الحرجة والأسرار والأمن والمراجعات — و**Evaluate** للCoverage (حتى Baseline) — و**Block when policy violation** للاعتماديات (سلف DEP-015 نمطاً) — والتحويل المستقبلي (Evaluate→Block) بقرار معتمد بعد Baseline — التفصيل: [D-111409](../engineering/development-environment/testing/automation/quality-gates-policy.md).

## العواقب (Consequences)

إيجابية: بوابات بأفعال صريحة — لا مرور صامت. سلبية: بلا Block كامل الآن — الأدوات بقراراتها.

## المخاطر (Risks)

Weak Coverage (§25) — "Coverage Baseline" تعالج حرفياً.

## الأثر الأمني (Security Impact)

QG-008/009 (الأسرار والأمن) Block مطلق — لا استثناء إلا الموثق.

## الأثر التشغيلي (Operational Impact)

001..004 الحية كما هي — أي توسع بقرارات.

## الأثر على الاختبار (Testing Impact)

بوابة PASS/FAIL نتيجة المسار (§3.1 — Merge Eligibility).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111409](../engineering/development-environment/testing/automation/quality-gates-policy.md).
