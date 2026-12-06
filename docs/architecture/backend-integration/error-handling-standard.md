# معيار معالجة أخطاء الباك إند (Backend Error Handling Standard)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار معالجة الأخطاء الموحد |
| **معرف الوثيقة** | MVB-PH10.8-BIR-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

سياسة معالجة موحدة — **"يجب أن تميز سياسة معالجة الأخطاء الموحدة"** (حرفياً §13) — بالفئات التسع.

## النطاق

**فئات الأخطاء التسع حرفياً §13:** Validation Error (مدخل غير صالح) · Authentication Error (لا يمكن إثبات الهوية) · Authorization Error (الفاعل بلا إذن) · Not Found (المورد غير موجود أو غير قابل للوصول) · Conflict (تعارض أعمال أو تزامن) · Domain Error (خرق ثابت أعمال) · Infrastructure Error (فشل قاعدة أو بنية) · External Integration Error (فشل مزود خارجي) · Internal Error (فشل نظام غير متوقع).

## التفاصيل التقنية

**الحرفيتان الحاكمتان §13:** **"يجب أن يترجم التطبيق استثناءات البنية إلى فئات أخطاء داخلية مستقرة"** و**"الـ API يكشف معلومات خطأ آمنة ومقصودة حصراً"** — **الأدلة الفعلية (جسد قائم من 10.2/10.6)**: شجرة الاستثناءات المشتركة `shared/exceptions/` (base.py) + **المعالج الموحد** `shared/api/exception_handler.py` — "يترجم شجرة الاستثناءات المشتركة إلى المغلف القياسي ويغلف أخطاء DRF بنفس الشكل" حرفياً — مسجل بbase.py:110 (`EXCEPTION_HANDLER: nexus_exception_handler`) — المغلف `{ success, data, message, error }` (REP-008) — الاتساق: EA-013/DI-017 (ترجمة أخطاء المحولات والاستمرارية) وISA-022/ISA-017 (أخطاء آمنة بلا تسريب) — الفئات التسع تنفذ بمواءمة الفئات الداخلية القائمة عند توسيع العقود (D-42).

## الاعتماديات

[EA-013](../external-adapters/error-translation-specification.md) · [DI-017](../data-integrity/error-translation-specification.md) · [shared/exception_handler](../../../apps/backend/shared/api/exception_handler.py) · [ADR-108-012](../../decisions/ADR-108-012-error-handling-standard.md) · D-42.

## معايير القبول

- AC-16: اتفاقيات معالجة الأخطاء معرفة (التسع + المعالج الموحد القائم).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §13 · EA-013/DI-017 · base.py:110 · D-42.
