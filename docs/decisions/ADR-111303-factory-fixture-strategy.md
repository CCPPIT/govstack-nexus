# ADR-111303: استراتيجية Factories وFixtures (Factory and Fixture Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111303 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§5.1 التعريف الحرفي: **"Factory هي آلية لإنشاء بيانات اختبار بطريقة منظمة وقابلة لإعادة الاستخدام"** — والقواعد الثمانية (§5.3) والحرفية: **"هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات"** — والجسد: صفر factories/fixtures/conftest (الاختبارات self-contained — فحص آلي — §27).

## بيان المشكلة (Problem)

أي استراتيجية factories تُعتمد بلا تأثير متبادل؟

## محددات القرار (Decision Drivers)

القواعد الثمانية (المسؤولية المحدودة والعزل) · سلف §10.3 ("تجنب Fixtures ضخمة") · الجسد (self-contained حي) · §27.

## البدائل (Options)

1. **conftest ضخم جامع** — مرفوض: القاعدة 4 ("تجنب الاعتماديات غير الضرورية") + سلف §10.3 صريح.
2. **بيانات مشتركة قابلة للتعديل** — مرفوض: القاعدة 8 حرفياً ("تجنب البيانات المشتركة القابلة للتعديل").
3. **بلا factories للأبد** — مرفوض: تكرار الإنشاء بعشرات الاختبارات (§5.1) — مرفوض هندسياً.

## القرار المقترح (Proposed Decision)

استراتيجية **Factory-المسؤولية-المحدودة**: Factory واحدة لنوع واحد (القاعدة 1) بDefault Valid وOverrides (2/3) واحترام Constraints (5) وInvalid منفصلة (7) — والهيكل المقترح (factories ×8 · fixtures ×4 · builders ×2) توثيقاً لا إنشاءاً — والبناء بقرار معتمد فوق الخمسة الحية (لا تعديلها) — التفصيل: [D-111303](../engineering/development-environment/testing/integration/factory-fixture-architecture.md).

## العواقب (Consequences)

إيجابية: عزل مطلق — فشل واحد لا يعدي. سلبية: تكرار بسيط مقصود — مقايضة العزل.

## المخاطر (Risks)

Shared Test Data (§26) — "عزل البيانات" تعالج.

## الأثر الأمني (Security Impact)

لا بيانات حساسة مشتركة — Default Valid آمنة حصراً.

## الأثر التشغيلي (Operational Impact)

صفر أعباء الآن — البنية بقرار.

## الأثر على الاختبار (Testing Impact)

الحي self-contained نمطاً — factories تضاف فوقه.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111303](../engineering/development-environment/testing/integration/factory-fixture-architecture.md).
