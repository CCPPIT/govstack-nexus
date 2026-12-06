# مواصفات أمان النشر وسلسلة التوريد — Deployment Security & Supply Chain

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمان النشر (D-111513 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111513 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق أمان النشر وسلسلة التوريد البرمجية (§17) — بجرد فعلي.

## النطاق

المتطلبات العشرة · المعايير والأدوات السبعة · الأسرار الستة.

## التفاصيل التقنية

### 1) متطلبات الأمان (§17.1 — العشرة)

Secure Build Environment · Least Privilege CI Permissions (سلفاً — D-111414) · Secret Management · Artifact Integrity Verification (D-111503) · Dependency Vulnerability Scanning (سلف DEP-009) · Container Image Scanning (D-111504) · SBOM Generation (سلف DEP-011 — SPDX/CycloneDX) · Build Provenance (D-111502) · Deployment Authorization · Audit Logging.

### 2) أمان سلسلة التوريد (§17.2 — السبعة) والحرفية الحاكمة

SPDX (SBOM) · CycloneDX (SBOM) · SLSA (Supply Chain Security Framework) · Sigstore (Artifact Signing) · Cosign (Container Image Signing) · Trivy (Security Scanning) · OSV Scanner (Dependency Vulnerabilities) — **والحرفية الحاكمة: "لا يعني إدراج هذه الأدوات اعتمادها؛ يجب تحديد الأولويات حسب مخاطر المشروع"** — متسقة مع سلفي SBOM (DEP-011) والأدوات (CQ-006/DEP-009/D-111414 — لا flip — التقاطعات موثقة) — والقرارات أداة-أداة.

### 3) إدارة الأسرار (§17.3 — المحظورات الستة)

يجب عدم تضمين: Database Passwords · API Tokens · Cloud Credentials · Private Keys · Signing Keys · Deployment Tokens — **داخل Source Code أو Container Images أو Build Artifacts أو Logs** — **متسقة حرفياً مع المطلق السلفي ("لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures" — CQ-006 و"No secrets in repository" — لا flip)** — والجسد: صفر أسرار بالمستودع (فاحصات مستمرة — قوالب .env.example آمنة — سلف CFG-006).

## الاعتماديات

[../dependencies/software-supply-chain-security.md](../dependencies/supply-chain-security-strategy.md) — DEP-008 السلفي · [../testing/automation/ci-security.md](../testing/automation/ci-security.md) — D-111414 · قرار ADR-111515.

## معايير القبول

AC-16 (توثيق Software Supply Chain Security) — العشرة والسبعة والستة بالحرفية.

## المراجع

- [../configuration/secrets-management-architecture.md](../configuration/secrets-management-architecture.md) — CFG-006 · [artifact-management.md](artifact-management.md) — Integrity · قرار ADR-111515.
