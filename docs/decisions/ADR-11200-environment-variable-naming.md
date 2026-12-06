# ADR-11200: تسمية متغيرات البيئة (Environment Variable Naming)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11200 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§8.1 الأمثلة والحرفية: **"هذه أسماء توضيحية وليست قائمة نهائية معتمدة"** — و§8.2 معيار التسمية الثماني — و§8.3 السجل السباعي والحرفية: **"القائمة النهائية يجب أن تُشتق من متطلبات التطبيقات والتكاملات المعتمدة"** — والجسد: القالب ببادئات موحدة (DJANGO_ · POSTGRES_ · STORAGE_ · EXTERNAL_ · AI_ · LOG_ · NEXT_PUBLIC_) ووثائق عربية لكل سطر و[مطلوب]/[اختياري] — و§24.

## بيان المشكلة (Problem)

أي معيار تسمية وسجل تُعتمد دون استبدال المعتمد؟

## محددات القرار (Decision Drivers)

الحرفيتان (توضيحية · اشتقاق بالاعتماد) · المعيار الثماني · القالب القائم (ROOT-008) · Duplicate Variables (Medium) · §24.

## البدائل (Options)

1. **تبني أسماء §8.1 (APP_ENV · DATABASE_URL) كمعتمدة** — مرفوض: الحرفية صريحة ("توضيحية") — والأسماء القائمة معتمدة سلفاً.
2. **تسمية حرة لكل مجموعة** — مرفوض: يخالف المعيار الثماني (Prefix · UPPER_SNAKE).
3. **بلا سجل مركزي** — مرفوض: §8.3 صريح — Duplicate Variables معالجه.

## القرار المقترح (Proposed Decision)

معيار **البادئات-الموحدة**: UPPER_SNAKE_CASE + بادئة واضحة حرفياً — والسجل المركزي (القالب + CFG-005) المرجع — وكل متغير جديد يشتق من اعتماده بقرار — وأسماء §8.3 مرجع وظيفي (المكافئات المشروعية: DJANGO_SETTINGS_MODULE≈APP_ENV · DJANGO_DEBUG≈APP_DEBUG · POSTGRES_*≈DATABASE_URL) — التفصيل: [CFG-005](../engineering/development-environment/configuration/environment-variables-registry.md).

## العواقب (Consequences)

إيجابية: صفر هجرة تسمية — القالب معتمد نمطاً. سلبية: بلا متغيرات جديدة — بقراراتها.

## المخاطر (Risks)

Duplicate Variables (Medium — §23) — Central Registry تعالج حرفياً.

## الأثر الأمني (Security Impact)

السمة Sensitive/Public بالسجل تحكم الكشف — NEXT_PUBLIC_ الوحيد.

## الأثر التشغيلي (Operational Impact)

التوثيق العربي لكل سطر مستمر — تجربة مطور موحدة.

## الأثر على الاختبار (Testing Impact)

testing.py بلا اعتماد متغيرات جديدة — عزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-005](../engineering/development-environment/configuration/environment-variables-registry.md).
