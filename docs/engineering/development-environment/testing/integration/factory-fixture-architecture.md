# معمارية Factories وFixtures — Factory & Fixture Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | Factories وFixtures (D-111303 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111303 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق معمارية Factories وFixtures (§5) — والتعريف الحرفي: **"Factory هي آلية لإنشاء بيانات اختبار بطريقة منظمة وقابلة لإعادة الاستخدام"** — **"بدلاً من تكرار إنشاء Provider أو Product في عشرات الاختبارات، نستخدم Factory موحدة تسمح بتحديد الخصائص المطلوبة"** — بجرد فعلي.

## النطاق

الهيكل المقترح · القواعد الثمانية · الجسد.

## التفاصيل التقنية

### 1) الهيكل المقترح (§5.2)

test_data/ بfactories الثمانية (identity · organization · provider · building_block · product · submission · assessment · workflow) وfixtures الأربعة (reference_data · api_responses · openapi_examples · scenarios) وbuilders الاثنين (service_blueprint · integration_scenario) — **"هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات"** (حرفياً) — والتماثل مع عقود المستودع الحية (integrations/govstack/building-blocks ×7 وadapters ×4 — جرد فعلي).

### 2) قواعد تصميم الـFactory (§5.3 — الثمانية)

1. كل Factory مسؤولة عن نوع محدد من البيانات. 2. دعم Default Valid Data. 3. دعم Custom Overrides. 4. **"تجنب الاعتماديات غير الضرورية بين Factories"**. 5. احترام Database Constraints. 6. دعم العلاقات بين Entities. 7. دعم Invalid Data Scenarios بصورة منفصلة. 8. **"تجنب البيانات المشتركة القابلة للتعديل بين الاختبارات"** — متسقة مع سلف §10.3 ("تجنب Fixtures ضخمة" — D-111207) والفصل الستي.

### 3) الجسد الحي

**صفر factories/fixtures/conftest** (فحص آلي — backend tests 11 py / 5 ملفات self-contained — 22 passed) — وFactory Boy/Faker غير مثبتين (dev trio مجمد — §27: إنشاء Factories أو Fixtures محظور) — والإنشاء بقرار معتمد بعد البوابة فوق الخمسة الحية (لا تعديلها — نمط §22).

## الاعتماديات

[test-data-management-policy.md](../test-data-management-policy.md) — D-111207 (الفصل الستي السلفي) · [test-isolation-policy.md](../test-isolation-policy.md) — D-111208 · قرار ADR-111303.

## معايير القبول

AC-04 (تحديد Factory and Fixture Strategy) — الهيكل والقواعد الثمانية بالحرفية.

## المراجع

- [scenario-data-catalog.md](scenario-data-catalog.md) — D-111305 · [../../../../../apps/backend/tests/](../../../../../apps/backend/tests/) — الجسد الحي · قرار ADR-111303.
