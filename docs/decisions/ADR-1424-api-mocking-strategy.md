# ADR-1424: استراتيجية محاكاة الـAPI (API Mocking Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1424 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§10.2 السباعية و§10.3 الأربعة ("حسب نوع التكامل، وليس بالضرورة تثبيت جميع الأدوات") و§10.5 الخماسية والحرفية: **"منع اعتبار Mock نتيجة دليلاً على نجاح التكامل الحقيقي"** — **والقائم**: integrations/ (27 ملفاً) يجرد التكاملات المستقبلية (building-blocks ×7 · adapters · external-providers · ai) + pytest mocking متاح + بلا Mock Server (§24: إعداد Mock Servers فعلية محظور).

## بيان المشكلة (Problem)

أي استراتيجية محاكاة تُعتمد وكيف تُربط بالعقود؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (Mock ليس دليلاً) · "حسب نوع التكامل" · Mock API Misinterpretation (High) · §24 · العقد api-v1.yaml القائم.

## البدائل (Alternatives)

1. **إعداد Mock Server شامل الآن** — مرفوض: §24 + بلا تكامل فعلي (integrations توثيقية).
2. **أداة واحدة إلزامياً للجميع** — مرفوض: "حسب نوع التكامل" حرفياً.
3. **محاكاة عشوائية بلا حوكمة** — مرفوض: الحرفية الحاكمة والخماسية.

## القرار المقترح (Proposed Decision)

استراتيجية **التكامل-القائد**: pytest mocking (متاح) أساس الوحدة الآن — وMock Server (Prism الأرجح توافقاً مع OpenAPI) لكل Building Block يُعتمد بقرار عند أول تكامل فعلي — والحوكمة الخماسية معيار ملزم (توثيق السيناريوهات · ربط بالعقد · **"منع اعتبار Mock دليلاً"** · اختبار الفشل · مراجعة التوافق) — التفصيل: [LS-008](../engineering/development-environment/local-services/api-mocking-specification.md).

## العواقب (Consequences)

إيجابية: بلا أدوات بلا حاجة — الحوكمة جاهزة. سلبية: بلا Mock خارجي الآن — pytest يكفي.

## المخاطر (Risks)

Mock API Misinterpretation (High — §23) — الحرفية الحاكمة تعالج حرفياً.

## الأثر الأمني (Security Impact)

بلا endpoints وهمية معروضة — سطح أقل.

## الأثر التشغيلي (Operational Impact)

بلا حاويات Mock — أخف — الجاهزية بقرار.

## الأثر على الاختبار (Testing Impact)

Mock API Response معلقة بالاختبار الخدمي — pytest mocking الحالي يغطي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-008](../engineering/development-environment/local-services/api-mocking-specification.md).
