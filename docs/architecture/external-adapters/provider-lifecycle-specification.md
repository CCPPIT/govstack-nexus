# مواصفة تهيئة المزودين ودورة حياتهم (Provider Configuration & Lifecycle Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تهيئة المزودين ودورة حياتهم |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-020 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

توثيق **فصل تهيئة المزودين عن منطق الأعمال** — الحقول المفاهيمية ودورة الحياة الستية وحوكمة التغيير (§21).

## النطاق

تصميم التهيئة — **الحقول مفاهيمية فقط** (حرفياً §21) — لا تهيئة مزودين فعلية (§28/D-38) — والدورة النهائية **تعرَّف بالحوكمة ومتطلبات إدارة المزودين** (حرفياً).

## التفاصيل التقنية

### 1) الحقول المفاهيمية الاثنا عشر (§21 حرفياً)

Provider ID · Provider Type · Adapter Type · Endpoint · Authentication Method · **Credential Reference** (مرجع لا قيمة — اتساق EA-012: لا أسرار بالتهيئة) · Supported Capabilities · API Version · **Timeout Profile** (ملف EA-008) · **Retry Profile** (ملف EA-009) · Enabled Status · Environment Scope — **حقول مفاهيمية فقط** (حرفياً).

### 2) دورة الحياة المقترحة (§21 حرفياً)

`PROPOSED → CONFIGURED → VALIDATED → ACTIVE → SUSPENDED/DISABLED → RETIRED` — **الدورة النهائية تعرَّف بالحوكمة ومتطلبات إدارة المزودين** (حرفياً) — والانتقالات بين الحالات تفرض بسلوك معتمد (اتساق نمط انتقالات الحالة DI-014 — لا تحديث مباشر).

### 3) حوكمة التغيير

**تغييرات التهيئة قابلة للتدقيق ومضبوطة-بالوصول** (Configuration changes must be auditable and access-controlled — حرفياً §21) — الاتساق: متطلبات التدقيق DI-016 (فاعل · سابق/جديد · نتيجة) والتهيئة قائمة-على-البيئة نمطاً (EA-006 — os.environ) حتى تعتمد بنية تهيئة أوضح (D-38).

## الاعتماديات

- [EA-006](provider-selection-specification.md) · [EA-008](timeout-policy-specification.md) · [EA-009](retry-policy-specification.md) · [EA-012](credential-management-specification.md).
- [../data-integrity/auditability-specification.md](../data-integrity/auditability-specification.md) — DI-016.
- [ADR-10712-020](../../decisions/ADR-10712-020-provider-configuration-lifecycle.md).

## معايير القبول

- AC-21: متطلبات دورة حياة المزود موثقة (الحقول المفاهيمية + الدورة الستية + حوكمة التغيير الحرفية).

## المراجع

1. مواصفة المرحلة 10.7.12 (§21).
2. [ADR-10712-020](../../decisions/ADR-10712-020-provider-configuration-lifecycle.md).
