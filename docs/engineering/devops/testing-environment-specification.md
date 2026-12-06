# مواصفة بيئة الاختبار (Testing Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة هندسة بيئة الاختبار |
| **معرف الوثيقة** | MVB-PH11-DEV-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

فصل أنواع الاختبارات السبعة — **"يجب أن تكون Test Environment مستقلة عن Production"** و**"لا تستخدم بيانات المستخدمين أو بيانات الحكومات الحقيقية دون تصريح وضوابط معتمدة"** (حرفياً §11).

## النطاق

**الأنواع السبعة حرفياً §11:** Unit Testing (الوحدات) · Integration Testing (التكامل) · API Testing (العقود والواجهات) · Architecture Testing (حدود المعمارية) · E2E Testing (رحلة المستخدم) · Security Testing (الضوابط الأمنية) · Performance Testing (الأداء).

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** شجرة tests/ بخمسة مجلدات قائمة — unit (3 ملفات: application/api/domain) · architecture (اختباران: طبقات + رسم وحدات) · contract وintegration وfunctional **مجلدات معلنة فارغة** تنشأ بنطاقها المعتمد — و22 اختباراً فعالة تمر حياً — E2E/Security/Performance خارج الشجرة الحالية وتنتقي أدواتها وفق المواصفات المعتمدة (Playwright وpytest مقترحا §3.1 — أدوات-مرشحة لا معتمدة — D-43) — **بيئة الاختبار**: testing.py معزولة كلياً (SQLite `:memory:` · MD5 · EAGER بلا وسيط · DRF throttles معطلة) وDJANGO_SETTINGS_MODULE=config.settings.testing بpyproject — **الاستقلالية**: بيئة الاختبار لا تلمس PostgreSQL/Redis (بقصدهما الحرفي §9) وPostgreSQL الاختبارية قرار معلق ([ADR-10715-005](../../decisions/ADR-10715-005-postgresql-test-environment.md)) — الاتساق: [PV-002](../../architecture/persistence-testing/test-environment-specification.md) (قواعد العزل السبع) و[BIR-016](../../architecture/backend-integration/testing-integration-matrix.md) (المصفوفة).

## الاعتماديات

[PV-002](../../architecture/persistence-testing/test-environment-specification.md) — العزل · [BIR-016](../../architecture/backend-integration/testing-integration-matrix.md) · [ADR-1111](../../decisions/ADR-1111-testing-environment.md) · D-43.

## معايير القبول

- AC-09: بيئة الاختبار محددة (السبعة + الاستقلالية الحرفية + الأدلة الفعلية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §11 · PV-002 · BIR-016 · D-43.
