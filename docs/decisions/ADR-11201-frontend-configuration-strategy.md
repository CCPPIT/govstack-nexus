# ADR-11201: استراتيجية تكوين الواجهة (Frontend Configuration Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11201 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§6.2 الحدّان الحرفيان (Public Variables ببادئة `NEXT_PUBLIC_` وفق آلية Next.js المعتمدة · Server-Only لا يُكشف) و§6.3 الأمن الستة والحرفية: **"عدم اعتبار المتغير العام وسيلة لحماية البيانات"** — والجسد: NEXT_PUBLIC_API_BASE_URL متغيراً عاماً وحيداً يستهلكه api-client.ts بأقواس وافتراضي آمن + صفر أسرار واجهة — وPublic Secret Exposure **Critical** — و§24: تعديل Next.js Configuration محظور.

## بيان المشكلة (Problem)

أي استراتيجية تكوين واجهة تُعتمد بحماية الحد العام؟

## محددات القرار (Decision Drivers)

الحدّان الحرفيان · الأمن الستة · Critical الحرفي · الجسد (متغير واحد موثق) · §24.

## البدائل (Options)

1. **توسيع المتغيرات العامة (Analytics · Flags) الآن** — مرفوض: بلا وظائف فعالة + §24 + مراجعة كل متغير.
2. **أسرار Server-Only بمتغيرات NEXT_PUBLIC_** — مرفوض: الحد صريح — Critical.
3. **الاعتماد على المتغير العام لحماية البيانات** — مرفوض: الحرفية المنعّة حرفياً.

## القرار المقترح (Proposed Decision)

استراتيجية **الحد-الموثق**: NEXT_PUBLIC_API_BASE_URL المتغير العام الوحيد المعتمد حالياً — وكل متغير عام جديد يمر بالمراجعة الستية بقرار — وServer-Only عبر آليات الخادم (لا bundle) — وPublic لا يحمي شيئاً (قيد دائم) — التفصيل: [CFG-003](../engineering/development-environment/configuration/frontend-configuration-specification.md).

## العواقب (Consequences)

إيجابية: الحد العام ضيق موثق — Critical محدود. سلبية: بلا تكوين واجهة إضافي — بقراراته.

## المخاطر (Risks)

Public Secret Exposure (**Critical — §23**) — Frontend Security Review تعالج.

## الأثر الأمني (Security Impact)

هذا القرار هو الحد — الصفر أسرار بBundle مستمر بالفاحص.

## الأثر التشغيلي (Operational Impact)

api-client القائم يعمل — بلا تغيير.

## الأثر على الاختبار (Testing Impact)

vitest والبناء بلا اعتماد متغيرات جديدة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-003](../engineering/development-environment/configuration/frontend-configuration-specification.md).
