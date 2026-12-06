# ADR-111214: استراتيجية اختبار الوصولية والتعريب (Accessibility Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111214 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§15.1 الوصولية السبعة وحرفية: **"يمكن تقييم axe-core ضمن الاختبارات الآلية، مع ضرورة إجراء مراجعات يدوية أيضاً"** و§15.2 التعريب التسعة والحرفية: **"يجب عدم افتراض أن نجاح العرض بالإنجليزية يعني نجاح واجهة RTL"** — والجسد الحي RTL: @nexus/i18n بconfig/locales.ts + messages/dictionaries.ts + **utilities/direction.ts** + اختبار `isRtlLocale` حي (utilities WS-009) — وaxe-core غير مثبت (§27).

## بيان المشكلة (Problem)

أي استراتيجية وصولية وتعريب تُعتمد بلا افتراضات؟

## محددات القرار (Decision Drivers)

الحرفيتان (آلي + يدوي معاً · RTL لا يُفترض) · الجسد الحي (direction.ts + isRtlLocale) · المنصة العربية-الإنجليزية · §27.

## البدائل (Options)

1. **axe-core آلي فقط** — مرفوض: الحرفية ("مع ضرورة إجراء مراجعات يدوية أيضاً") — الآلي جزئي.
2. **الرضا عن الإنجليزية** — مرفوض: الحرفية صريحة ("لا ينبغي افتراض") — RTL يختبر ذاته.
3. **بلا اختبار تعريب** — مرفوض: المنصة ثنائية اللغة معلنة (Document Control + §15) — التهميل.

## القرار المقترح (Proposed Decision)

استراتيجية **الآلي-واليدوي-معاً**: axe-core بقرار معتمد (ضمن الاختبارات الآلية) + المراجعات اليدوية إلزامية موازية — والتعريب: RTL Layout والمزج والتواريخ والأرقام والعملات (التسعة) اختبارات صريحة (Playwright visual بقرار ADR-111204) — والأساس الحي (direction.ts + isRtlLocale + locales.ts) معتمداً نمطاً — التفصيل: [D-111210](../engineering/development-environment/testing/e2e-testing-specification.md).

## العواقب (Consequences)

إيجابية: الأساس RTL الحي معتمد — المنصة ثنائية اللغة محمية. سلبية: بلا فحص آلي شامل — الأدوات بقراراتها.

## المخاطر (Risks)

واجهات RTL مخذلة (الحرفية المنعّة) — الاختبارات الصريحة تعالج.

## الأثر الأمني (Security Impact)

Form Error Announcements (§15.1) — رسائل الخطأ لا تكشف الحساس (سلاسل CFG/LDW).

## الأثر التشغيلي (Operational Impact)

i18n القائمة كما هي — الأدوات بقرار.

## الأثر على الاختبار (Testing Impact)

isRtlLocale الحي نمط اختبار التعريب — الامتداد فوقه.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111210](../engineering/development-environment/testing/e2e-testing-specification.md).
