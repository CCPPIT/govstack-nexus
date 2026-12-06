# مواصفة التعريب والتدويل (Internationalization Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة التعريب والتدويل — العربية والإنجليزية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية التدويل (§11): **"GOVSTACK NEXUS يستهدف سوقاً عالمياً؛ لذلك يجب تصميم البيئة لدعم تعدد اللغات"** — اللغتان الأوليتان والمتطلبات التسعة — والحرفية الفاصلة: **"يجب اختبار أن RTL ليس مجرد تغيير اتجاه النص، بل يشمل تخطيط المكونات والأيقونات والجداول والتنقل"**.

## النطاق

التصميم — **بلا تثبيت مكتبة** (§24 حرفياً) — والقائم: بنية i18n كاملة حية.

## التفاصيل التقنية

### اللغات الأولية (§11 حرفياً) — الأدلة الفعلية

**English · Arabic** — والمثبت: packages/i18n ب**locales/ar وlocales/en** (ثلاث namespaces لكل لغة: navigation · common · validation) — SUPPORTED_LOCALES وDEFAULT_LOCALE بالحزمة — **والافتراضي الفعلي: العربية** (middleware: "كوكي المستخدم ثم ترويسة المتصفح ثم الافتراضي العربي").

### المتطلبات التسعة (§11 حرفياً — بالأدلة)

| المتطلب | الدليل الفعلي |
|---|---|
| Translation Resource Management | ✓ namespaces مركزة (ar/en ×3) + src/messages وutilities بالحزمة |
| Locale-Based Routing Assessment | ✓ **[locale] فعلي بApp Router** + middleware الكشف (كوكي→ترويسة→افتراضي) — التقييم انتهى نتيجة قائمة |
| RTL Layout Support | العربية الافتراضية + الرموز الثنائية الاتجاه — **الاختبار الكامل بقرار اختبار مستقبلي** |
| LTR Layout Support | الإنجليزية بالبنية نفسها |
| Date and Time Localization | مرشح — utilities بالحزمة عند الحاجة |
| Number Formatting | مرشح |
| Currency Formatting | مرشح — رهن قدرات المنصة المالية |
| Translation Key Governance | namespaces ثلاثية موحدة — التوسعة بقرار |
| Avoid Hardcoded UI Text | المبدأ الحاكم — المصدر locales حصراً |

### الحرفية الفاصلة (RTL الكامل)

**"يجب اختبار أن RTL ليس مجرد تغيير اتجاه النص، بل يشمل تخطيط المكونات والأيقونات والجداول والتنقل"** — الحالة: البنية القائمة (widgets · بوابات · navigation namespace) مصممة ثنائية الاتجاه — والاختبار الآلي الكامل (سيناريو Arabic RTL/LTR — TR المستهدفة §15.3) معلق بأدوات الاختبار المرشحة (ADR-1345/ADR-1350) — لا اختبار جديد الآن (§24).

### المكتبة المرشحة

**i18next Ecosystem** (§4 حرفياً) — والقرار النهائي ببوابة ADR-1342 — والبنية القائمة (namespaces + config + messages + utilities) توافق نمط i18next — التحويل/التثبيت بقرار معتمد حصراً.

## الاعتماديات

[ADR-1342 مكتبة التعريب](../../../decisions/ADR-1342-internationalization-library.md) · [packages/i18n](../../../../packages/i18n/) · [middleware القائم](../../../../apps/web/src/middleware.ts) · [FE-006 RTL بالتنسيق](styling-architecture.md).

## معايير القبول

- **AC-10**: i18n and RTL Strategy is Defined — التسعة والحرفية الفاصلة أعلاه.
- packages/i18n وmiddleware كما هما — صفر مكتبة جديدة (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. سجلات البوابة السبعية (REP-002) — [locale] routing.
