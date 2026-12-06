# مواصفة معيار معالجة الأخطاء (Error Handling Standard)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معيار معالجة الأخطاء الموحد — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-08 |
| **الخرج المرتبط** | BE-008 — Error Handling Standard |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق شجرة الاستثناءات الموحدة وترجمتها إلى استجابات قياسية — بلا Stack Traces أو تفاصيل داخلية للمستخدم النهائي.

## النطاق

- **يشمل:** فئات الأخطاء الست (§12)، الشجرة المنفذة، خريطة HTTP، الرسائل الآمنة.
- **لا يشمل:** التتبع الخارجي (Exception Tracking — سياسة DOC-09/المراقبة المستقبلية).

## التفاصيل التقنية

### 1) فئات الأخطاء الست (§12) — الحالة المنفذة

| الفئة | المصدر | المعالجة المنفذة |
|---|---|---|
| Domain Exceptions | shared/exceptions + domain/exceptions (NexusError جذراً) | user_message عربي + code + http_status على الصنف |
| Application Exceptions | ترفع Domain أو تعرف استثناءات تنسيق | عبر نفس الشجرة إلى المغلف |
| Infrastructure Exceptions | أخطاء مستودعات/اتصال | ترجم لاستثناءات Application قبل الخروج |
| API Exception Mapping | shared/api/exception_handler.nexus_exception_handler | الجدول أدناه |
| Consistent Error Responses | error_response: {success,data,message,error{code,message,details}} | المغلف حصراً |
| Safe Error Messages | رسائل عربية مفهومة؛ التفاصيل التقنية للسجلات لا للمستخدم | القاعدة صارمة |

### 2) خريطة الاستثناء إلى HTTP (المنفذة والموثقة)

| الاستثناء | HTTP | Code |
|---|---|---|
| Validation (حقول DRF) | 422 | VALIDATION_ERROR |
| Domain Validation (بريد/اسم) | 422 | INVALID_EMAIL · INVALID_FULL_NAME |
| Domain Error عام | 400 | DOMAIN/APPLICATION_ERROR |
| Permission Denied | 403 | PERMISSION_DENIED |
| Not Found | 404 | NOT_FOUND · USER_NOT_FOUND |
| Conflict / Invalid State | 409 | CONFLICT · INVALID_USER_STATE |
| غير مصنف (DRF) | حسب DRF | DRF_ERROR مُغلَّف |

### 3) قاعدة الشجرة

كل استثناء أعمال جديد يرث NexusError ويحدد (code · user_message · http_status) عند التعريف — لا استثناءات خام تخرج للعرض، ولا except خامل يبتلع الفشل.

## الاعتماديات

- [api-foundation.md](api-foundation.md) · [logging-standards.md](logging-standards.md).
- [../../../apps/backend/shared/exceptions/base.py](../../../apps/backend/shared/exceptions/base.py) — الجذر المنفذ.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق Error Handling | الفئات الست + الخريطة + قواعد الأمان |

## المراجع

1. خطة MVB-PH10.5 (§12).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
