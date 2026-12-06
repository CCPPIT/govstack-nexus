# نموذج تهديد النظام — System Threat Model

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | نموذج التهديد (D-111802 — §4 و§5) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111802 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق النمذجة المنهجية للتهديدات (§4) — دورة الحياة التسعية والأصول — بجرد فعلي.

## النطاق

أهداف النمذجة الثمانية · الدورة التسعية · الأصول الثلاثية.

## التفاصيل التقنية

### 1) أهداف النمذجة والدورة (§4.1 و§4.2 — الثمانية والتسعية)

تحديد الأصول الحساسة · حدود الثقة · المهاجمون المحتملون · مسارات الهجوم · نقاط الضعف · الاحتمالية والتأثير · ضوابط التخفيف · ربط التهديدات بالمتطلبات والاختبارات — والدورة: System Understanding → Asset Identification → Architecture Decomposition → Trust Boundary Analysis → Threat Identification → Risk Assessment → Mitigation Design → Security Test Design → Validation and Review.

### 2) أصول الأعمال (§5.1 — AST-001..010)

| Asset ID | Asset | Security Importance |
|---|---|---|
| AST-001 | Government Service Blueprints | High |
| AST-002 | Building Block Catalog | High |
| AST-003 | Provider Information | High |
| AST-004 | Software Products and Versions | High |
| AST-005 | Compliance Evidence | High |
| AST-006 | Government Organization Data | **Critical** |
| AST-007 | User Identity Data | **Critical** |
| AST-008 | Access Policies | **Critical** |
| AST-009 | Audit Records | High |
| AST-010 | Deployment Configurations | **Critical** |

### 3) الأصول التقنية والتصنيف (§5.2 و§5.3) والحرفية

الأصول التقنية الثلاثة عشرية (PostgreSQL · Object Storage · Backend APIs · Frontend · Authentication Services · Workers · CI/CD · IaC · Secrets Manager · Encryption Keys · External Integrations · Container Images · Backup Systems) — **"هذه مستويات مقترحة تحتاج إلى مواءمة مع سياسة تصنيف البيانات الحكومية المعتمدة لكل بيئة"** (Public · Internal · Confidential · Restricted · Critical) — **والجسد الحي**: الأصول التصورية مقابلة بالجرد الفعلي (PostgreSQL وRedis حيتان بcompose · CI فعلي بci.yml · IaC وSecrets Manager وEncryption Keys صفراً فعلياً — سلف 11.1.16/11.1.17 المجمدة — لا أصول سحابية — Data Sovereignty سلفاً §4.1 — لا flip).

## الاعتماديات

[../security/iam-architecture.md](../security/iam-architecture.md) — D-111702 · [stride-analysis.md](stride-analysis.md) — D-111803 · قرار ADR-111801 وADR-111802.

## معايير القبول

AC-02 (تحديد الأصول الحساسة) وAC-04 (إعداد System Threat Model) — العشرة والثلاثة عشرية بالحرفية والجرد.

## المراجع

- [attack-surface-inventory.md](attack-surface-inventory.md) — D-111804 · [threat-risk-register.md](threat-risk-register.md) — D-111807 · قرارا ADR-111801 وADR-111802.
