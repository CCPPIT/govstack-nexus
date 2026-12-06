# ADR-1371: إطار اختبار الـBackend (Testing Framework)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1371 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§16.2 الأدوات الست و**"يجب اختيار الأدوات بعد Compatibility Review"** حرفياً — **والقائم**: pytest>=8.3,<9 + pytest-django>=4.9,<5 (dev trio) + 22 اختباراً حياً (unit + architecture) + ini_options (DJANGO_SETTINGS_MODULE=config.settings.testing) — وFactory Boy وCoverage غير مثبتتين — و§21: Pending.

## بيان المشكلة (Problem)

أي إطار يُعتمد رسمياً وكيف تتعمم الطبقات السبع والأدوات المتبقية؟

## محددات القرار (Decision Drivers)

القائم الحي · Compatibility Review حرفياً · §25 (لا تثبيت) · فجوتا Coverage وContract المسجلتان.

## البدائل (Alternatives)

1. **unittest خام** — مرفوض: pytest القائم أغنى وبوابة CI القائمة عليه.
2. **إضافة Factory Boy + Coverage الآن** — مرفوض: §25 — تصعد بقرار بعد المراجعة.
3. **استبدال pytest-django** — مرفوض: بلا حاجة — القائم يلبي العزل الست.

## القرار المقترح (Proposed Decision)

**pytest + pytest-django** الإطار المعتمد-المقترح (القائم الحي) — Factory Boy وCoverage وأدوات الأنواع تصعد بقرار بعد Compatibility Review ([BE-019](../engineering/development-environment/backend/compatibility-audit-plan.md)) — الطبقات السبع خريطة التعميم التدريجي — التفصيل: [BE-014](../engineering/development-environment/backend/testing-specification.md).

## العواقب (Consequences)

إيجابية: أساس حي بلا استبدال — العزل منفذ بالكامل. سلبية: Coverage وFactory Boy معلقة بقرار — الفجوات موثقة.

## المخاطر (Risks)

Database Test Contamination (High) — :memory: + EAGER تعالجان.

## الأثر الأمني (Security Impact)

عزل التكاملات الخارجية بالاختبار — لا وسيط ولا شبكة.

## الأثر التشغيلي (Operational Impact)

بوابة pytest tests/unit -q بالـCI — سريعة ومستقرة.

## الأثر على الاختبار (Testing Impact)

هذا القرار هو البنية — السبع خريطة السقف.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-014](../engineering/development-environment/backend/testing-specification.md).
