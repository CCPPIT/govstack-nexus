# ADR-11202: معمارية Django Settings (Django Settings Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11202 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§7.1 البنية المقترحة والحرفية: **"هذه بنية مقترحة، ويجب مراجعتها مع بنية Django الفعلية قبل إنشائها"** — و§7.3 الفئات الخمس عشرة و§7.4 الأمن الثمانية — والجسد الفعلي: `apps/backend/config/settings/` بالملفات الأربعة (base · development · testing · production) **باستثناء staging.py** — DEBUG: base False · dev True · testing False · prod False ("إلزامياً") — ALLOWED_HOSTS: أساس فارغ بأمان · إنتاج من env حصراً — و§24: تعديل Settings محظور.

## بيان المشكلة (Problem)

أي معمارية settings تُعتمد وكيف تُوثق الفجوة؟

## محددات القرار (Decision Drivers)

الحرفية (مراجعة البنية الفعلية قبل الإنشاء) · الفجوة الموثقة (staging) · الأمن الثماني المنفذ جزئياً · الفئات الخمس عشرة مرجعاً · §24.

## البدائل (Options)

1. **إنشاء staging.py الآن** — مرفوض: §24 حصراً — بقرار ADR-11199 المعتمد.
2. **ملف settings واحد شامل** — مرفوض: يهدم الفصل المعتمد (BE-009 · CFG-002).
3. **تغيير base.py لاستقبال كل البيئات** — مرفوض: "الأساس فارغ بأمان" نمط معتمد.

## القرار المقترح (Proposed Decision)

معمارية **الوراثة-البيئية-القائمة**: base → {development · testing · production} معتمدة نمطاً — وstaging.py الامتداد الوحيد المخطط (بقرار معتمد بعد البوابة — ملاحظة مسار apps/backend الفعلي) — والفئات الخمس عشرة مرجع امتداد المجموعات — والأمن الثماني معيار القيم — التفصيل: [CFG-004](../engineering/development-environment/configuration/backend-configuration-specification.md).

## العواقب (Consequences)

إيجابية: البنية الحية معتمدة بلا هدم — الفجوة بقرارها. سلبية: بلا staging فعلي — معلق بالبوابة.

## المخاطر (Risks)

Invalid Configuration (High — §23) — Schema Validation (CFG-008) تعالج.

## الأثر الأمني (Security Impact)

DEBUG=False إلزامياً بالإنتاج — "منفذ" حرفياً بالتعليق.

## الأثر التشغيلي (Operational Impact)

DJANGO_SETTINGS_MODULE يدير الانتقال — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

testing.py معزول (:memory: · MD5 · EAGER) — شاهده 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-004](../engineering/development-environment/configuration/backend-configuration-specification.md).
