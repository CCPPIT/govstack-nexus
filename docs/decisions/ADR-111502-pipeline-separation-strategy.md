# ADR-111502: استراتيجية فصل الـPipeline (Pipeline Separation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111502 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§5.1 الفئات الثمانية (PR · Main Branch · Build · Security · Release · Deployment · Scheduled · Recovery) والمبدأ الحاكم: **"لا ينبغي دمج جميع العمليات في Workflow ضخم يصعب فهمه وصيانته"** — والصفات الست (Modular · Reusable · Independently Observable · Secure · Versioned · Auditable) — والجسد: ci.yml الوحيد (نمط مسار واحد بسيط — §28: لا Workflows جديدة).

## بيان المشكلة (Problem)

كيف تُفصل عمليات التسليم دون Workflow ضخم؟

## محددات القرار (Decision Drivers)

المبدأ الحاكم (لا Workflow ضخم) · الفئات الثمانية · الصفات الست · الجسد (ci.yml الوحيد) · §28.

## البدائل (Options)

1. **Workflow ضخم جامع** — مرفوض: المبدأ صريح ("ضخم يصعب فهمه وصيانته").
2. **الفئات الثمانية فوراً** — مرفوض: §28 (إنشاء Workflows محظور) — وOver-Engineered CI/CD (§27) — التدرج §30.
3. **بلا فصل للأبد** — مرفوض: التصنيف هدف معلن (CD-001) — والنمو يحتاجه.

## القرار المقترح (Proposed Decision)

استراتيجية **الفصل-التدريجي-المعياري**: ci.yml الحي (PR Pipeline الفعلي — Stage 1) معتمداً نمطاً — والفئات الباقية (Build · Security · Release · Deployment · Scheduled · Recovery) تُنشأ Workflow-Workflow بقراراتها المعتمدة عند بلوغ مراحل §30 — بالصفات الست معياراً — التفصيل: [D-111501](../engineering/development-environment/cicd/cicd-architecture.md).

## العواقب (Consequences)

إيجابية: لا ضخامة — الفصل عند الحاجة الفعلية. سلبية: مسار واحد الآن — الامتداد بقرارات.

## المخاطر (Risks)

Over-Engineered CI/CD (§27) — "Progressive Adoption" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Secure وAuditable صفة كل Workflow — وسلف الأمان العشري.

## الأثر التشغيلي (Operational Impact)

ci.yml الوحيد كما هو — أي Workflow جديد بقرار.

## الأثر على الاختبار (Testing Impact)

Validation Pipeline (المرحلة الأولى) حي فعلاً — Stage 1 معتمد نمطاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111501](../engineering/development-environment/cicd/cicd-architecture.md).
