# استراتيجية الاختبارات الأمنية — Security Testing Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الاختبارات الأمنية (D-111209 — §11 و§21 و§8.1) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111209 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق اختبارات المصادقة والصلاحيات والعزل المؤسسي (§11) وأمن بيئة الاختبار (§21) — **"هذه المنطقة عالية الأهمية في GOVSTACK NEXUS"** — بالحرفية الأمنية الحاكمة: **"لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة؛ يجب اختبار رفض الطلب غير المصرح به من Backend نفسه"** — بجرد فعلي.

## النطاق

المصادقة السبعة · الصلاحيات الستة · العزل المؤسسي الخمسة · أمن بيئة الاختبار.

## التفاصيل التقنية

### 1) اختبار المصادقة (§11.1 — السبعة)

Valid Login · Invalid Credentials · Expired Sessions · Token Expiration · Token Revocation · MFA Behavior where implemented · Session Security — والجسد: بلا اختبارات مصادقة مستقلة (فاحص الطبقات يضمن عزل IAM — والبنية القائمة بادئات الجلسة الدنيا سلفاً) — والتوسع بقرار (§27: لا كتابة اختبارات الآن).

### 2) اختبار الصلاحيات (§11.2 — الأدوار الستة)

Public Visitor · Software Provider · Technical Reviewer · Compliance Assessor · Marketplace Admin · Governance Admin — والحرفية: **"هذه أدوار مقترحة ضمن تصور المنصة، ويجب مطابقتها مع RBAC Model المعتمد"** — والجسد: سلسلة access-control (DBE) والIAM المعزول (فاحص layers) سلفاً — والمطابقة عند أول وحدة صلاحيات فعالة بقرار.

### 3) اختبار عزل المؤسسات (§11.3 — الخمسة) والحرفية الحاكمة

User Cannot Access Another Organization's Data · Provider Cannot Modify Another Provider's Products · Reviewer Access Is Properly Scoped · Organization-Level Data Isolation · Cross-Tenant API Access Is Rejected — **"يجب اختبار محاولات تجاوز الصلاحيات على مستوى API وDatabase Query وApplication Service"** — والحرفية الحاكمة: **"لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة؛ يجب اختبار رفض الطلب غير المصرح به من Backend نفسه"** — والجسد: عزل المؤسسات سلفاً (DBE-014 — "التقاطع ممنوع") — والاختبارات الحية الصريحة بقرار (سلسلة security-testing).

### 4) أمن بيئة الاختبار (§21 — العشرية)

Credentials (Test-only credentials) · Database (Isolated test database) · Personal Data (Synthetic or approved sanitized data) · Secrets (**No secrets in repository**) · Network (Restrict unnecessary outbound access) · External APIs (Mock or sandbox endpoints) · Logs (No sensitive information) · Cleanup (Controlled test data cleanup) · Access (Least Privilege) · CI (Protected credentials and permissions) — والحرفية الحاكمة: **"يجب التعامل مع Test Environment باعتبارها بيئة قد تحتوي على أسرار وبيانات، وليست بيئة آمنة تلقائياً"** — والجسد الحي يوفي الأهم: :memory: معزولة · صفر أسرار بالمستودع (فاحصات مستمرة) · بلا اتصالات خارجية (EAGER + بلا شبكة بالوحدات) · سجلات نظيفة (LDW-008) — وUnauthorized Access بنود E2E (منع الوصول غير المصرح — D-111210).

## الاعتماديات

[test-data-management-policy.md](test-data-management-policy.md) — D-111207 · [../database/access-control-specification.md](../database/access-control-specification.md) — IAM السلفي · [../configuration/secrets-management-architecture.md](../configuration/secrets-management-architecture.md) — CFG-006 · قرار ADR-111209/111214.

## معايير القبول

AC-10 (تحديد Authentication Testing) — السبعة · AC-11 (تحديد Authorization Testing) — الستة والحرفية الأمنية الحاكمة · AC-19 (تحديد Security Controls لبيئة الاختبار) — العشرية.

## المراجع

- [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE-005/014 · [phase-readiness-report.md](phase-readiness-report.md) — Missing Authorization Tests (§26) · قرار ADR-111209.
