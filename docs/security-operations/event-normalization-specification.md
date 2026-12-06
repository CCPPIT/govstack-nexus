# مواصفة تطبيع الأحداث — Event Normalization Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تطبيع الأحداث (D-111905 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111905 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توحيد تنسيق الأحداث القادمة من الأنظمة المختلفة وإثرائها وربطها — بجرد فعلي.

## النطاق

التطبيع · الإثراء الثمانية · الربط.

## التفاصيل التقنية

### 1) التطبيع والإثراء (§8.1 و§8.2 — الثمانية)

تحويل السجلات المختلفة إلى نموذج موحد (Schema D-111903) — والإثراء بالسياق الثماني: User Role · Organization · Tenant · Resource Classification · Source Service · Environment · Threat Intelligence Context · Previous Related Events — **والجسد الحي**: Organization وTenant بحقول السجل السلفية (organization_id — D-111706 وABAC) وEnvironment بالبيئات الثلاث السلفية (development/staging/production — سلف CFG) وUser Role بأدوار RBAC السبعة السلفية — لا flip.

### 2) ربط الأحداث (§8.3) والحرفية

مثال السلسلة (Failed Login Attempts → Successful Login → Unusual Administrative Action → Large Data Export → Correlated Security Alert) — **"هذا سيناريو افتراضي لتوضيح تحليل الأحداث، وليس ادعاء بوجود حادث"** — متسقة حرفياً مع سلاسل الصدق السلفية ("هذه سيناريوهات اختبار مقترحة، وليست نتائج اختبار فعلية" — §31 — D-111801 — لا flip — التطابق الموضوعي) — والربط يقود إلى Alert Management (§12 — D-111910).

### 3) الجسد

التطبيع والربط طبقتا المعالجة (Processing وAnalytics — §4.2 — D-111901) — وSchema الموحد نموذج §6.3 (D-111903) — وصفر معالجة فعلية (صفر Collectors — فحص آلي) — والربط إطار Correlation Rules عند التفعيل (بوابة §31).

## الاعتماديات

[security-event-taxonomy.md](security-event-taxonomy.md) — D-111904 · [logging-architecture.md](logging-architecture.md) — D-111903 · قرار ADR-111905.

## معايير القبول

AC-06 (توثيق Event Normalization) — التطبيع والإثراء والربط بالحرفية.

## المراجع

- [siem-evaluation.md](siem-evaluation.md) — D-111906 · [security-alert-management.md](security-alert-management.md) — D-111910 · قرارا ADR-111905 وADR-111908.
