# مصفوفة اعتماديات الخدمات — Service Dependency Matrix

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة الاعتماديات (D-112004 — §4.1 و§19.1) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق الاعتماديات بين الخدمات والخارجية بأثر فشلها واستراتيجية الاستمرارية — بجرد فعلي.

## النطاق

الاعتماديات الداخلية · الخارجية السبعة · الجسد.

## التفاصيل التقنية

### 1) الاعتماديات الخارجية (§19.1 — السبعة)

| Dependency | Failure Impact | Continuity Strategy |
|---|---|---|
| Cloud Provider | Infrastructure Outage | Recovery Strategy |
| Identity Provider | Authentication Failure | Approved Fallback |
| Payment Provider | Payment Operations Failure | Deferred Processing |
| Messaging Provider | Notification Delay | Queue and Retry |
| External Building Block | Integration Failure | Adapter Isolation |
| AI Model Provider | AI Features Unavailable | Graceful Degradation |

### 2) الاتساق والجسد

متسقة حرفياً مع سلاسل السلف (لا Cloud معتمد — D-111607 · IdP غير موصول — D-111702 · لا AI Runtime — D-111821 · Adapter Isolation بنمط integrations/ السلفية — لا flip) — **والجسد الحي (الجرد الدقيق)**: الاعتماديات الفعلية الحية محدودة (nexus-postgres · nexus-redis · celery بcompose — والبقية تصورية بلا اتصالات فعلية) — وصفر مصفوفة اعتماديات موثقة مالكياً (Gate 1 — §32) — وFailover بلا بنية بديلة (فحص آلي).

## الاعتماديات

[critical-business-services-catalog.md](critical-business-services-catalog.md) — D-112003 · [business-continuity-architecture.md](business-continuity-architecture.md) — §19 · قرار ADR-112002.

## معايير القبول

AC-04 (تحديد الاعتماديات بين الخدمات) — السبعة بالأثر والاستراتيجية والجسد الحي.

## المراجع

- [rto-rpo-requirements-matrix.md](rto-rpo-requirements-matrix.md) — D-112005 · [../engineering/infrastructure/environment-provisioning.md](../engineering/infrastructure/environment-provisioning.md) — البيئات سلفاً · قرار ADR-112002.
