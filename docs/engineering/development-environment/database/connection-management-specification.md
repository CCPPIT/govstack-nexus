# مواصفة إدارة الاتصالات — Connection Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة إدارة الاتصالات (DBE-009 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق سياسة إدارة الاتصالات (§12) — **"يجب ألا يتم اختيار قيم Connection Limits قبل تحديد موارد قاعدة البيانات والحمل المتوقع"** (حرفياً) — دون تعديل الإعدادات (§25).

## النطاق

الموضوعات السبعة المطلوبة — بجرد فعلي يوثق ما قائم وما معلق.

## التفاصيل التقنية

### 1) الموضوعات السبعة — الحالة الفعلية

| الموضوع | الوضع الفعلي |
|---|---|
| Connection Lifecycle | ملتقط جزئياً — **CONN_MAX_AGE=60 بالإنتاج** ("إعادة استخدام الاتصالات لمدة دقيقة لتحسين الأداء" — تعليق production.py الحرفي) · التطوير والاختبار بالافتراضي (0 — اتصال لكل طلب) |
| Connection Timeout | بلا قيمة صريحة — افتراضيات المشغل — تقييم بقرار ADR-1389 |
| Connection Reuse | CONN_MAX_AGE=60 إنتاجاً — قرار التعميم على التطوير معلق |
| Persistent Connections | غير مفعل (لا CONN_MAX_AGE=None) — التقييم معلق بالحمل |
| Connection Limits | **معلق حرفياً** — "قبل تحديد موارد قاعدة البيانات والحمل المتوقع" — لا حدود الآن |
| Connection Failure Handling | معالج الاستثناءات الموحد + إعادة تشغيل الحاويات (restart unless-stopped) |
| Transaction Boundaries | عرف المستودع: ATOMIC_REQUESTS غير مفعل — المعاملات بUse Cases عند الحاجة (عرف BE-011) |

### 2) موضع القرار

القيم الفعلية القائمة (60 إنتاجاً · افتراضيات غيره) تُوثق كما هي (§25) — الحسم النهائي للسياسة (Timeout · Limits · Persistent · Pooling) بقرار ADR-1389 (Pending) **بعد** تحديد الموارد والحمل — وPooler مستقبلي (pgbouncer مثلاً) بقرار نشر مستقل.

### 3) الحدود

لا تعديل CONN_MAX_AGE أو إضافة Pooling (§25: Database Configuration Changes NOT AUTHORIZED) · لا قياس حمل الآن (بيئة تشغيل معلقة).

## الاعتماديات

[django-connectivity-specification.md](django-connectivity-specification.md) · [monitoring-specification.md](monitoring-specification.md) · قرار ADR-1389.

## معايير القبول

AC-11 (متطلبات إدارة الاتصال معرفة) — السبع بالحالة والحرفية الحاكمة — تخفيف Excessive Connections (High).

## المراجع

- [../backend/database-connectivity-specification.md](../backend/database-connectivity-specification.md) — BE-011 · [database-readiness-report.md](database-readiness-report.md).
