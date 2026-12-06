# معمارية بيانات الاختبار — Test Data Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيانات الاختبار (D-111301 — §3 و§2) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111301 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق معمارية بيانات الاختبار (§3) — التعريف الحرفي: **"Test Data هي البيانات التي تستخدمها الاختبارات للتحقق من صحة وظائف النظام وسلوكه"** — والحرفية الحاكمة: **"يجب ألا تكون هذه البيانات عشوائية بالكامل أو غير منظمة؛ بل يجب تصميمها بما يعكس سيناريوهات الأعمال المهمة"** — مدفوعة بمنطق المرحلة: **"لا ينبغي أن تتطلب عملية تطوير كل ميزة الاتصال بالخدمات الحقيقية"** — بجرد فعلي.

## النطاق

الفئات التسعة · المخطط المعماري · الجسد الحي.

## التفاصيل التقنية

### 1) فئات بيانات الاختبار (§3.2 — التسعة)

| الفئة | الوصف | المثال المعلن |
|---|---|---|
| Static Test Data | بيانات ثابتة معروفة | Status Codes |
| Synthetic Data | بيانات اصطناعية مولدة | Test Organizations |
| Fixture Data | بيانات جاهزة للاختبارات | Sample Product |
| Factory Data | بيانات تُنشأ عند الحاجة | Provider Factory |
| Scenario Data | بيانات لسيناريو كامل | Submission Workflow |
| Boundary Data | بيانات لاختبار الحدود | Empty or Maximum Inputs |
| Negative Data | بيانات الحالات غير الصحيحة | Invalid API Payload |
| Performance Data | بيانات أحمال الاختبار | Large Catalog Dataset |
| Contract Data | بيانات مطابقة لعقود API | OpenAPI Examples |

### 2) المخطط المعماري (§3.3)

Test Data Architecture → مساراتها الست (Static Reference Data · Synthetic Data Generator · Factories · Fixtures · Scenario Builder) → Test Database → Mock Services (عبر Scenario Builder) → Test Execution — **"هذه بنية مستهدفة"** نمطاً (اتساق سلف D-111201 — §4.3).

### 3) الجسد الحي (بجرد فعلي)

الاختبارات الحية **self-contained بلا بيانات خارجية**: pytest ×5 ملفات (22 passed — الكيانات تُبنى داخل الاختبار ذاته) وvitest ×3 (بلا fixtures) — أي أن الفئتين Factory/Scenario **غير ممثلتين بعد** (صفر factories/fixtures — فحص آلي) — والبناء المستقبلي بقرارات هذه المرحلة (D-111303/D-111305) — و§27: توليد بيانات اختبار فعلية محظور.

## الاعتماديات

[test-data-management-policy.md](../test-data-management-policy.md) — D-111207 السلفي · [../../../../../integrations/govstack/contracts/](../../../../../integrations/govstack/contracts/) — العقود الحية · قرار ADR-111301.

## معايير القبول

AC-01 (توثيق Test Data Architecture) — هذه الوثيقة · AC-02 (تحديد أنواع بيانات الاختبار) — الفئات التسعة.

## المراجع

- [synthetic-data-specification.md](synthetic-data-specification.md) — D-111302 · [scenario-data-catalog.md](scenario-data-catalog.md) — D-111305 · قرار ADR-111301.
