# ADR-1367: هيكل وحدات الـBackend (Backend Module Structure)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1367 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§8.3 المرشحة العشر + §10.2 هيكل الوحدة — **"هذه Bounded Contexts مرشحة للنقاش وليست جميعها ضمن MVP المعتمد"** حرفياً — **والفعلي أغنى**: modules ب**16 وحدة** (identity_access مطبَّقة كاملة الطبقات ب44 ملفاً + 15 معلنة placeholder) + shared kernel بطبقاته + workers/ (tasks · schedules · monitoring) — و§25: إنشاء Django Apps محظور.

## بيان المشكلة (Problem)

أي هيكل وحدات يُعتمد رسمياً وكيف تُدار الـ15 المعلنة دون طبقات شكلية؟

## محددات القرار (Decision Drivers)

الفعلي الأغنى (16 vs 10) · §25 · الحرفية §10.3 "لا ينبغي إنشاء طبقات شكلية دون قيمة حقيقية" · فاحص الطبقات الآلي.

## البدائل (Alternatives)

1. **حصر الوحدات بالعشر §8.3** — مرفوض: يحذف الست الفعلية (block_composition · country_profiles · deployments · notifications · sandbox · software_products) القائمة من مراحل 10.x.
2. **تفريغ طبقات كاملة للـ15 الآن** — مرفوض: الطبقات الشكلية حرفياً + §25.
3. **إعادة تسمية** — مرفوض: §25 والتمديدات (marketplace_catalog · audit_governance) أوضح.

## القرار المقترح (Proposed Decision)

اعتماد الهيكل القائم رسمياً: **16 وحدة** (المطبَّقة المرجع identity_access + المعلنة بملف واحد) + shared kernel + workers — هيكل الوحدة §10.2 معيار كل وحدة مستقبلية تُبنى **عند أول كود فعلي بقرار** — لا إعادة هيكلة الآن — التفصيل: [BE-007](../engineering/development-environment/backend/backend-structure-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالجسد الفعلي — الحرفية الشكلية محترمة. سلبية: الـ15 تظل placeholders حتى قرارات تنفيذها.

## المخاطر (Risks)

Django Domain Coupling (High — §24) — فاحص الطبقات يعالج.

## الأثر الأمني (Security Impact)

حدود وحدات واضحة تضيق سطح التأثير (Blast Radius).

## الأثر التشغيلي (Operational Impact)

تقسيم عمل الفريق على السياقات — Scalable.

## الأثر على الاختبار (Testing Impact)

اختبارات معمارية (test_module_graph.py) تحرس الرسم بين الوحدات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-007](../engineering/development-environment/backend/backend-structure-specification.md).
