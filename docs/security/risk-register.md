# سجل المخاطر الأمنية — Security Risk Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل المخاطر (D-111722 — §26) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111722 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

تسجيل المخاطر الأمنية (§26) — العشر بتأثيرها ومعالجتها المعلنة حرفياً — بجرد فعلي.

## النطاق

المخاطر R-111701..R-111710 · المعالجات · التقاطعات السلفية.

## التفاصيل التقنية

### 1) سجل المخاطر (§26 — حرفياً)

| Risk ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-111701 | Hardcoded Secrets | **Critical** | Centralized Secrets Management |
| R-111702 | Overprivileged Accounts | High | Least Privilege and Access Reviews |
| R-111703 | Identity Compromise | **Critical** | MFA and Risk-Based Controls |
| R-111704 | Cross-Tenant Data Exposure | **Critical** | Tenant Isolation and Authorization Tests |
| R-111705 | Weak Service Authentication | High | Workload Identity |
| R-111706 | Key Compromise | **Critical** | KMS and Key Rotation |
| R-111707 | Network Misconfiguration | High | Segmentation and IaC Scanning |
| R-111708 | Supply Chain Attack | High | Dependency and Artifact Security |
| R-111709 | Missing Audit Evidence | High | Centralized Audit Logging |
| R-111710 | Inadequate Incident Response | High | Incident Response Procedures |

### 2) التقاطعات الموثقة بالسلفيات

R-111701: قاعدة الصفر السلفية ("لا سر داخل Git أبداً" — security-standards.md — والفحص الآلي المستمر — D-111709) · R-111702: Least Privilege مبدأ سلفي (§3.2 — D-111701) · R-111703: MFA للحسابات الإدارية (D-111703) · R-111704: Tenant Isolation متطلب سلفي (§7.4 — D-111704) وCross-Tenant نمط سلاسل الفصل · R-111705: الهويات قصيرة العمر (D-111708) · R-111706: فصل المفاتيح والتدوير (D-111710) · R-111707: لا منفذ بلا موافقة (D-111713) · R-111708: سلاسل DEP السلفية (D-111513/D-111414) · R-111709: LDW-008 والسجلات النظيفة (D-111718) · R-111710: خطة الاستجابة والدورة السبعية (D-111719).

### 3) الجسد

صفر مخاطر منفذة (لا Cloud ولا IAM ولا Secrets Manager — §27) — والسجل إطار التقييم المستمر (Risk Management — §20.1 — D-111720) — والقرارات الأمنية تسجل بالاعتمادات (AC-23).

## الاعتماديات

[adr-register.md](adr-register.md) — D-111721 · [validation-plan.md](validation-plan.md) — D-111723 · [../engineering/infrastructure/infrastructure-security.md](../engineering/infrastructure/infrastructure-security.md) — D-111612.

## معايير القبول

AC-23 (تسجيل القرارات والمخاطر والاعتمادات — المخاطر) — العشر بالتأثير والمعالجة والتقاطعات.

## المراجع

- [infrastructure-security-architecture.md](infrastructure-security-architecture.md) — D-111701 · [security-standards.md](security-standards.md) — قاعدة الصفر · [validation-plan.md](validation-plan.md) — D-111723.
