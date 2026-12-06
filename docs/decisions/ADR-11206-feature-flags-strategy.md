# ADR-11206: استراتيجية Feature Flags (Feature Flags Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11206 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§14 الأمثلة الخمسة (AI Architect · Building Block Composer · Government Sandbox · Advanced Compliance · Experimental Integrations) والتمايز الثلاثي (Flag ≠ Env Config ≠ Authorization Policy) والحرفيتان: **"Feature Flags ليست بديلاً عن Authentication أو Authorization"** و**"أي نظام Feature Flags مركزي أو ديناميكي يخضع لتصميم واعتماد مستقل"** — والجسد: **صفر Feature Flags** بالكود أو القالب (فحص آلي — AI_PROVIDER=none تعطيل مستوى تكوين) — و§24: إنشاء Feature Flags Service محظور.

## بيان المشكلة (Problem)

متى وأي نمط ميزات تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفيتان · التمايز الثلاثي · الغياب الفعلي (بلا وظائف مفغلة) · §24 · Unnecessary Services (سلفاً).

## البدائل (Options)

1. **Feature Flags Service مركزي الآن** — مرفوض: §24 حصراً + "تصميم واعتماد مستقل" + بلا حاجة.
2. **flags متعددة بالقالب استباقياً** — مرفوض: لا وظائف فعالة — تضخم بلا حاجة (الحرفية الأم لسلاسل السلف).
3. **استخدام العلم بديلاً عن الصلاحيات** — مرفوض: الحرفية الأولى صريحة.

## القرار المقترح (Proposed Decision)

استراتيجية **التكوين-أولاً**: عند أول وظيفة تحتاج تفعيلاً: متغير تكوين موثق بالسجل (نمط AI_PROVIDER=none) بقرار — والنظام المركزي أو الديناميكي (إن لزم) بتصميم واعتماد مستقلين حرفياً — والتمييز الثلاثي معيار التصميم (العلم يخفي؛ الصلاحية تفوض) — التفصيل: [CFG-010](../engineering/development-environment/configuration/feature-flags-assessment.md).

## العواقب (Consequences)

إيجابية: صفر تضخم — المسار الجاهز موثق. سلبية: بلا أتمتة ميزات — بقراراتها.

## المخاطر (Risks)

Unnecessary Services (سلفاً High) — التكوين-أولاً يعالج.

## الأثر الأمني (Security Impact)

العلم لا يفوض — Authorization منفصلة إلزامياً.

## الأثر التشغيلي (Operational Impact)

AI_PROVIDER نمط التبديل القائم — بلا خدمة جديدة.

## الأثر على الاختبار (Testing Impact)

بلا flags اختبارية — الحزمة العازلة كما هي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-010](../engineering/development-environment/configuration/feature-flags-assessment.md).
