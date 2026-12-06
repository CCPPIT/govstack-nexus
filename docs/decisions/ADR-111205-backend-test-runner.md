# ADR-111205: مشغل اختبارات الخلفية (Backend Test Runner)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111205 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§6.1 المكدس والحرفية: **"هذه قائمة مرشحين؛ لا يلزم اعتمادها جميعاً"** — والجسد الحي: **pytest (Main Python Test Runner) + pytest-django مثبتان فعلاً** (dev trio + DJANGO_SETTINGS_MODULE=config.settings.testing + ci.yml "python -m pytest tests/unit -q") بخمسة ملفات حية (22 passed) — وunittest الداخلي غير مستخدم — و§27.

## بيان المشكلة (Problem)

أي مشغل اختبارات خلفية يُعتمد؟

## محددات القرار (Decision Drivers)

الجسد الحي (pytest يعمل فعلاً) · الحرفية (لا يلزم اعتماد الجميع) · CI الحي (tests/unit -q) · §27.

## البدائل (Options)

1. **unittest القياسي** — مرفوض: يهدم الخمسة الحية والconfig القائمة — pytest-django تكامل أعمق.
2. **مشغلان بالتوازي** — مرفوض: "عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها" (سلف CQ-011).
3. **بلا مشغل موحد** — مرفوض: CI الحي pytest حصراً — التشتت يعارض.

## القرار المقترح (Proposed Decision)

اعتماد **pytest + pytest-django** مشغلاً رسمياً للخلفية — تأكيداً للمثبتين فعلاً (الخمسة الحية — 22 passed) — بالطبقات الخمس (Domain · Application · Infrastructure · Presentation · Architecture) — والامتداد (Factories · Coverage · Property-Based) بقرارات فوق المشغل ذاته — التفصيل: [D-111204](../engineering/development-environment/testing/backend-testing-specification.md).

## العواقب (Consequences)

إيجابية: لا هجرة — الخمسة الحية والCI معتمدة نمطاً. سلبية: بلا توسع — بقراراته.

## المخاطر (Risks)

Toolchain Complexity (§26) — مشغل واحد تكامله pytest-django.

## الأثر الأمني (Security Impact)

MD5PasswordHasher بالاختبارات (سرعة لا أمن التخزين الحقيقي) — معلن بالإعدادات.

## الأثر التشغيلي (Operational Impact)

ci.yml القائم كما هو — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

الخمسة الحية نمط الاعتماد — الحي 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111204](../engineering/development-environment/testing/backend-testing-specification.md).
