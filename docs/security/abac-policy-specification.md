# مواصفات السياسات السياقية — ABAC Policy Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات ABAC (D-111706 — §7.2) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111706 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق التحكم بالخصائص والسياق (§7.2) — ABAC يساعد على بناء سياسات دقيقة تتجاوز الصلاحيات العامة للأدوار — بجرد فعلي.

## النطاق

المثال الرسمي · مكونات السياسة · الجسد.

## التفاصيل التقنية

### 1) مثال السياسة المعلن (§7.2 — حرفياً)

```
ALLOW ACCESS WHEN:

user.role == "Technical Reviewer"

AND

submission.status == "Under Review"

AND

submission.assigned_reviewer_id == user.id

AND

user.organization_id != submission.provider_organization_id
```

— **والسياسة تجمع شرطاً تنافعياً حاكماً**: فصل المراجع عن مؤسسة المزود (organization_id != provider_organization_id — نمط فصل المصالح — Separation of Duties سلفاً — §3.5).

### 2) مكونات السياسة

الهوية (user.role · user.id · user.organization_id) · المورد (submission.status · assigned_reviewer_id · provider_organization_id) — **والأسماء المطابقة لنمط سلاسل التقديمات السلفية** (Technical Reviewer دور سلفي — D-111209 — لا flip) — والسياسات تُقيَّم بPolicy Engine عند الحاجة (D-111704 — مشروطاً).

### 3) الجسد

identity_access الوحدة الحية (application/domain) نمط تقييم السياسات — وصفر Engine مثبت — وObject-Level Authorization متطلب §7.4 (D-111704) يتحقق بالشروط الموردية حرفياً (submission.assigned_reviewer_id == user.id) — والاختبار بنمط سلاسل RBAC السلفية (رفض الطلب غير المصرح من Backend).

## الاعتماديات

[rbac-matrix.md](rbac-matrix.md) — D-111705 · [zero-trust-architecture.md](zero-trust-architecture.md) — D-111712 · قرار ADR-111705.

## معايير القبول

AC-07 (توثيق ABAC Strategy) — المثال الحرفي والمكونات وفصل المصالح.

## المراجع

- [authorization-specification.md](authorization-specification.md) — D-111704 · [../../apps/backend/modules/identity_access/](../../apps/backend/modules/identity_access/) — الحي · قرار ADR-111705.
