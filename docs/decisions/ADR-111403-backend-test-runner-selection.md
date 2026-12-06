# ADR-111403: اختيار مشغل اختبارات الخادم (Backend Test Runner Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111403 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§6.1 المرشحون الثمانية — والجسد الحي: **pytest + pytest-django مشغلان فعليان** (dev trio + 22 passed + ci.yml:47 + backend:test — القرار ADR-111205 سلفاً المعتمد-باللصق نمطاً) — وtests بفئاتها الخمس (unit/architecture حيتان · contract/integration/functional placeholders) — و§26.

## بيان المشكلة (Problem)

أي مشغل خلفية يُعتمد لأتمتة المسار؟

## محددات القرار (Decision Drivers)

الجسد الحي (pytest يعمل فعلاً) · الاستقلالية (§3.1) · CI الحي (tests/unit -q) · §26.

## البدائل (Options)

1. **unittest القياسي** — مرفوض: يهدم الخمسة الحية والCI — pytest-django تكامل أعمق.
2. **مشغلان للخلفية** — مرفوض: سلف CQ-011 ("أدوات متعددة تؤدي الوظيفة نفسها").
3. **دمج المشغلين** — مرفوض: الاستقلالية حرفياً (§3.1).

## القرار المقترح (Proposed Decision)

اعتماد **pytest + pytest-django** مشغلاً رسمياً لأتمتة الخلفية — تأكيداً للمثبتين فعلاً والسلفي — بالطبقات الخمس (§6.2 — الجسد بنيته قائمة بالفئات الخمس فعلاً) — والامتداد (Factories · Coverage · Property-Based · Testcontainers) بقرارات فوق المشغل ذاته — التفصيل: [D-111404](../engineering/development-environment/testing/automation/backend-test-automation.md).

## العواقب (Consequences)

إيجابية: لا هجرة — الخمسة الحية والCI معتمدة نمطاً. سلبية: بلا توسع — بقراراته.

## المخاطر (Risks)

Over-Engineering (§25) — مشغل واحد تكامله pytest-django.

## الأثر الأمني (Security Impact)

MD5PasswordHasher بالاختبارات معلن — لا أسرار.

## الأثر التشغيلي (Operational Impact)

ci.yml القائم كما هو — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

الخمسة الحية نمط الشارد الثاني (Backend Unit — D-111413).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111404](../engineering/development-environment/testing/automation/backend-test-automation.md).
