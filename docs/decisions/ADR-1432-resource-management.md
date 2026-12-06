# ADR-1432: إدارة الموارد (Resource Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1432 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§17 الاهتمامات الخمسة والحرفية: **"يجب أن تكون البيئة قابلة للتشغيل على جهاز المطور دون استهلاك موارد غير ضروري"** — **والقائم**: خمس حاويات (بلا limits ذاكرة/CPU معلنة) + volumes دائمة + Excessive Resource Consumption (Medium) — وقياس فعلي معلق (Device Audit بWSA-011.2) — و§24: لا تعديل compose.

## بيان المشكلة (Problem)

أي سياسة موارد تُعتمد رسمياً ومتى تُحدد الحدود؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (بلا استهلاك غير ضروري) · "بلا قيم قبل الموارد والحمل" (عرف BE-009/DBE-009) · §24 · Excessive Resource Consumption (Medium) — Minimal Profile معالجه.

## البدائل (Alternatives)

1. **حدود resources للحواف الآن** — مرفوض: §24 (تعديل compose) + بلا قياس فعلي.
2. **بلا سياسة نهائياً** — مرفوض: Medium صريح — السياسة إلزامية.
3. **قياس أداء الآن** — مرفوض: بيئة التشغيل الفعلية معلقة.

## القرار المقترح (Proposed Decision)

سياسة **الاختصار-القائد**: الاهتمامات الخمسة معيار مراقبة — الخدمة الجديدة تبرر استهلاكها حصراً (الحرفية الأم) — والحدود الرقمية (limits · maxmemory) بقرار معتمد **بعد** قياس فعلي على بيئة تشغيل حقيقية — وملف التطوير الأدنى (ADR-1434) أداة التخفيف الفورية — التفصيل: [LS-015](../engineering/development-environment/local-services/resource-requirements.md).

## العواقب (Consequences)

إيجابية: بلا أرقام عشوائية — السياسة حاكمة قبل الحدود. سلبية: بلا limits قائمة — الحاوية غير مقيدة مؤقتاً (موثق).

## المخاطر (Risks)

Excessive Resource Consumption (Medium — §23) — Minimal Profile والسياسة يعالجان.

## الأثر الأمني (Security Impact)

بلا أثر مباشر — الحدود جزء التشغيل الآمن.

## الأثر التشغيلي (Operational Impact)

الاختبار بلا موارد حاويات — Lightweight حرفياً.

## الأثر على الاختبار (Testing Impact)

22 اختباراً بلا حاويات — صفر موارد اختبارية زائدة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-015](../engineering/development-environment/local-services/resource-requirements.md).
