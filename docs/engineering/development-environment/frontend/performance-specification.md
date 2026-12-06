# مواصفة أداء الواجهة الأمامية (Performance Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أداء ومراقبة الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

هندسة الأداء (§18): **"إعداد البيئة لمراقبة وتحسين"** المجالات العشرة — والحرفية الحاكمة: **"لا يتم وضع أهداف رقمية نهائية للأداء قبل تحديد NFRs وقياس Baseline"**.

## النطاق

التصميم — **بلا قياس أو أهداف رقمية** (§24 حرفياً) — والقائم: أساس بناء محسّن قائم.

## التفاصيل التقنية

### مجالات المراقبة والتحسين العشرة (§18 حرفياً — بالأدلة/الحالة)

| المجال | الدليل الفعلي / الحالة |
|---|---|
| Bundle Size | transpilePackages للحزم الست المصدرية — القياس بقرار (أدوات غير مثبتة) |
| JavaScript Execution | Server-first بنمط FSD — تقليل Client-Side (§8.2 حرفياً) |
| Rendering Performance | reactStrictMode + استراتيجية العرض لكل صفحة (FE-004 §8.3) |
| Image Optimization | مرشح — بقرار عند أول صور فعلية |
| Font Loading | مرشح — بقرار مع تحميل الخطوط العربية |
| Network Requests | العميل المركزي + Network Inspection (WSA-012) |
| Caching Strategy | turbo cache للبناء — كاش التطبيق بقرار |
| Core Web Vitals | **القياس بقرار** — بلا Baseline حالياً |
| Route Loading | حزم البوابات تفصل التحميل لكل بوابة |
| Component Rendering | widgets مركبة قابلة للفصل |

### الحرفية الحاكمة

**"لا يتم وضع أهداف رقمية نهائية للأداء قبل تحديد NFRs وقياس Baseline"** — وNFRs المستهدفة بمستندات المتطلبات — والقياس الفعلي (Lighthouse/Web Vitals) يتطلب بيئة تشغيل حية وأدوات غير مثبتة (§24) — القرار ببوابة ADR-1349.

### أساس البناء القائم (كما هو)

turbo build حي (Compiled successfully 2.2s بالفحص) — build بdependsOn ^build — والذاكرة turbo cache — وPageExtensions الحصرية تقلص المسح — كلها قائمة بلا تعديل.

## الاعتماديات

[ADR-1349 مراقبة الأداء](../../../decisions/ADR-1349-performance-monitoring.md) · [FE-004 استراتيجية العرض](nextjs-environment-specification.md) · [مخاطر R-9 Slow Build](frontend-architecture-specification.md) (§23) — التخفيف: Build Optimization.

## معايير القبول

- **AC-15**: Performance Requirements are Identified — العشرة والحرفية الحاكمة أعلاه.
- صفر قياس أو أهداف رقمية — التصميم حصراً (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-016 سير العمل](frontend-developer-workflow.md) (Build Validation).
