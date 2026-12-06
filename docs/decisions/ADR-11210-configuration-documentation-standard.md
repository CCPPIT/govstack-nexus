# ADR-11210: معيار توثيق التكوين (Configuration Documentation Standard)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11210 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§18 السمات العشر (Name · Description · Type · Required · Default · Sensitive · Scope · Environments · Validation · Owner) والحرفية: **"يجب أن تكون الوثائق متزامنة مع ملفات الإعدادات الفعلية"** — و§9.2 قواعد الملفات والحرفية: **"يجب عدم افتراض أن ملف .env واحد مناسب لجميع الخدمات أو البيئات"** — و§19 الهيكل المقترح والحرفية: **"هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات حالياً"** — والجسد: القالب الموثق عربياً لكل سطر + docs/configuration غير منشأة (فحص آلي) — وMissing Documentation (Medium) — و§24.

## بيان المشكلة (Problem)

أي معيار توثيق يُعتمد ومتى تُبنى الواجهة التوثيقية؟

## محددات القرار (Decision Drivers)

السمات العشر · الحرفيات الثلاث · القالب القائم (نصف السمات منفذة) · Medium الحرفي · §24.

## البدائل (Options)

1. **إنشاء docs/configuration/ المقترح الآن** — مرفوض: §24 + الحرفية ("لا يعني إنشاء...") — الترحيل بقرار.
2. **توثيق جزئي يكفي** — مرفوض: "متزامنة مع الملفات الفعلية" قيد كامل.
3. **بلا معيار** — مرفوض: §18 صريح — Medium معالجه.

## القرار المقترح (Proposed Decision)

معيار **السمات-العشر-الملزمة**: كل متغير جديد يوثق بالسمات العشر كاملة (القالب الحالي وافٍ أول ست — الامتداد بمعيار الجديد) — والمزامنة قيد دائم (أي متغير بلا سجل = انحراف CFG-013) — ووثائق السلسلة القائمة (CFG-001..016) تغطي موضوعات §19 — والترحيل لهيكل §19 (إن وافق) بقرار معتمد — التفصيل: [CFG-014](../engineering/development-environment/configuration/configuration-documentation-standard.md).

## العواقب (Consequences)

إيجابية: توثيق كامل قابل للتحقق — Registry متزامن. سلبية: بلا واجهة توثيقية منفصلة — السلسلة القائمة تغطي.

## المخاطر (Risks)

Missing Documentation (Medium — §23) — Configuration Registry تعالج حرفياً.

## الأثر الأمني (Security Impact)

السمات Sensitive/Owner تحكم الوصول والمسؤولية.

## الأثر التشغيلي (Operational Impact)

القالب الموثق عربياً مرجع المطور — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

بلا أثر مباشر — التوثيق لا يعدل التشغيل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-014](../engineering/development-environment/configuration/configuration-documentation-standard.md).
