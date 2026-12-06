# مواصفات التفويض — Authorization Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات التفويض (D-111704 — §7.1 و§7.3 و§7.4) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111704 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق ما يُسمح للهوية بفعله بعد التحقق منها (§7) — بالحرفية الحاكمة: **"التحقق من الصلاحيات في Backend وليس في واجهة المستخدم فقط"** — بجرد فعلي.

## النطاق

استراتيجية RBAC+ABAC · المتطلبات الستة · الجسد.

## التفاصيل التقنية

### 1) استراتيجية الجمع (§7.3 — الثلاثية)

RBAC لتحديد الأدوار الأساسية · ABAC لتحديد صلاحيات الوصول حسب السياق · Policy Engine لتقييم السياسات المعقدة عند الحاجة — **وPolicy Engine مشروط ("عند الحاجة") اتساقاً مع نمط التقييم المؤجل السلفي (OPA — §12.3 — لا تضخيم — لا flip)** — والتفصيل ب[rbac-matrix.md](rbac-matrix.md) (الأدوار) و[abac-policy-specification.md](abac-policy-specification.md) (السياسات السياقية).

### 2) متطلبات التفويض (§7.4 — الستة)

**"منع الوصول غير المصرح به إلى بيانات المؤسسات الأخرى"** · تطبيق Object-Level Authorization · **"التحقق من الصلاحيات في Backend وليس في واجهة المستخدم فقط"** · تطبيق Tenant Isolation عند دعم تعدد المؤسسات · مراجعة الصلاحيات دورياً · تسجيل العمليات الحساسة — **متسقة حرفياً مع سلاسل السلف (اختبار الرفض من Backend — D-111209: "لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة؛ يجب اختبار رفض الطلب غير المصرح به من Backend نفسه" — لا flip — التطابق الموضوعي)**.

### 3) الجسد

identity_access الوحدة الحية (application/domain — Clean Architecture) نمط طبقة التفويض — وصفر Policy Engine مثبت (فحص آلي — §27: إنشاء OAuth Clients محظور) — والTenant Isolation بمتطلبات §21 (D-111720 — لا اختيار نموذج قبل اعتماد المعمارية).

## الاعتماديات

[rbac-matrix.md](rbac-matrix.md) — D-111705 · [abac-policy-specification.md](abac-policy-specification.md) — D-111706 · قرار ADR-111704 وADR-111705.

## معايير القبول

AC-05 (توثيق Authorization Requirements) — الاستراتيجية والستة بالحرفية والاتساق.

## المراجع

- [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — سلاسل RBAC السلفية · [../../apps/backend/modules/identity_access/](../../apps/backend/modules/identity_access/) — الحي · قرارا ADR-111704 وADR-111705.
