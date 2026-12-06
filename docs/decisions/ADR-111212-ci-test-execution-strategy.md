# ADR-111212: استراتيجية تنفيذ اختبارات CI (CI Test Execution Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111212 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§17.1 المسار العشري و§17.2 الثلاثية (Local · PR CI · Scheduled CI) والحرفية: **"هذه سياسة مقترحة قابلة للتعديل حسب زمن التنفيذ وتكلفة CI"** — والجسد الحي: PR CI يشغل Code Quality + Unit فعلاً ("python -m pytest tests/unit -q" + "pnpm test" عبر turbo + Block on Failure) — وبلا Scheduled CI (§27: تشغيل CI Pipelines محظور — وCON-014 سلفاً لا خطوط جديدة).

## بيان المشكلة (Problem)

أي استراتيجية تنفيذ CI تُعتمد دون إبطاء الدمج؟

## محددات القرار (Decision Drivers)

الثلاثية · الحرفية (قابلة للتعديل حسب الزمن والتكلفة) · الجسد الحي (Unit بالPR فعلاً) · CON-014 · §27.

## البدائل (Options)

1. **الكل في كل PR** — مرفوض: الثلاثية صريحة (Selected/E2E حصراً) + Long CI Execution (§26).
2. **Scheduled CI الآن** — مرفوض: §27 (تشغيل CI Pipelines محظور) + CON-014 — بقرار.
3. **بلا اختبارات بالCI** — مرفوض: الجسد الحي (Unit بالPR فعلاً) — تراجع بلا مبرر.

## القرار المقترح (Proposed Decision)

استراتيجية **التنفيذ-الثلاثي-المدروس**: Local (الكل الممكن) · PR CI (Unit حي الآن + Selected وفق الأدوات المعتمدة) · Scheduled CI (Broader suite — بقرار معتمد يعدل ci.yml بعد البوابة) — والحرفية قيد التكييف (الزمن والتكلفة) — والتوازي بقرار ADR-111210 — والقيم الحية (Unit Yes×3) معتمدة نمطاً — التفصيل: [D-111212](../engineering/development-environment/testing/ci-testing-pipeline-specification.md).

## العواقب (Consequences)

إيجابية: الدمج سريع — الوحدات حارس فوري حي. سلبية: بلا Scheduled شامل — الامتداد بقرار.

## المخاطر (Risks)

Long CI Execution (§26) — "Parallel Execution and Sharding" تعالج (بقرار العزل).

## الأثر الأمني (Security Impact)

Security Checks: Yes بالPR (§17.2) — بقرار الأداة (سلف CQ-006/DEP-009).

## الأثر التشغيلي (Operational Impact)

ci.yml القائم كما هو — التعديل الوحيد بقرار معتمد.

## الأثر على الاختبار (Testing Impact)

QG-04 حي (22 passed) نمط البوابة — Schedule يوسع لا يبدل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111212](../engineering/development-environment/testing/ci-testing-pipeline-specification.md).
