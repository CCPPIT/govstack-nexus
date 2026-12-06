# مصفوفة الأدوار والصلاحيات — RBAC Matrix

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة RBAC (D-111705 — §7.1) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111705 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق مصفوفة الأدوار (§7.1) — والحرفية الحاكمة: **"هذه الأدوار مقترحة، وتحتاج إلى اعتمادها ضمن Identity and Access Management Architecture"** — بجرد فعلي.

## النطاق

الأدوار السبعة · المصفوفة · الاتساق السلفي.

## التفاصيل التقنية

### 1) الأدوار المقترحة (§7.1 — السبعة)

| Role | Permissions |
|---|---|
| Platform Admin | إدارة المنصة |
| Organization Admin | إدارة المؤسسة |
| Provider | إدارة المنتجات والتقديمات التابعة له |
| Technical Reviewer | مراجعة الجوانب التقنية |
| Compliance Assessor | تقييم المطابقة |
| Government Architect | تصميم الخدمات الحكومية |
| Auditor | الاطلاع على سجلات التدقيق |

### 2) الحرفية والاتساق السلفي

**"هذه الأدوار مقترحة، وتحتاج إلى اعتمادها ضمن Identity and Access Management Architecture"** — **متسقة حرفياً مع أدوار RBAC السبعة السلفية (D-111209 — "الأدوار هنا مقترحة، ويجب مطابقتها مع الهيكل التنظيمي الفعلي" نمطاً — و"مطابقة الأدوار" قاعدة سلفية — لا flip — السبع هنا تعرض بالمنصة العالمية)** — والجدول يتقاطع موضوعياً مع فئات الهويات البشرية الثمانية (§5.1 — D-111702 — Auditor وTechnical Reviewer وCompliance Assessor وGovernment Architect مشتركة حرفياً).

### 3) الجسد

identity_access الوحدة الحية نمط التطبيق — وصفر أدوار منشأة فعلياً (لا أعضاء ولا Assignments — فحص آلي) — والمصفوفة إطار اعتماد المستقبل (بقرار IAM — ADR-111701 — PENDING) — وABAC يرسم فوقها (D-111706 — السياق لا يستبدل الأدوار).

## الاعتماديات

[iam-architecture.md](iam-architecture.md) — D-111702 · [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — الأدوار السلفية · قرار ADR-111704.

## معايير القبول

AC-06 (إعداد RBAC Matrix) — السبعة بالحرفية والتقاطع الموثق.

## المراجع

- [authorization-specification.md](authorization-specification.md) — D-111704 · [abac-policy-specification.md](abac-policy-specification.md) — D-111706 · قرار ADR-111704.
