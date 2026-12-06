# مواصفات اختبار الأسرار والتشفير — Secrets & Cryptographic Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الأسرار والتشفير (D-111818 — §22) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111818 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق التحقق من عدم تسرب الأسرار أو إساءة استخدام المفاتيح (§22) — والحرفية الحاكمة: **"أي Secret يتم اكتشافه يجب التعامل معه كاحتمال تعرض حقيقي، وتقييم الحاجة إلى إلغائه أو تدويره وفق إجراء معتمد"** — بجرد فعلي.

## النطاق

المجالات الحادية عشرية · المرشحون الأربعة · الحرفية.

## التفاصيل التقنية

### 1) مجالات الاختبار (§22 — الحادية عشرية)

Secrets in Source Code · Secrets in Git History · Secrets in Build Artifacts · Secrets in Logs · Secrets in Frontend Bundles · Environment Separation · Secret Access Authorization · Key Access Authorization · Key Rotation · Certificate Expiration · TLS Configuration — **متسقة حرفياً مع سلاسل السلف (المحظورات الستة "داخل Source Code أو Container Images أو Build Artifacts أو Logs" — D-111513 · "No Secrets in Git" وState Files — D-111709/D-111611 · منع الحساسات بالسجلات — LDW-008 — لا flip — الأحداث ST-010 وST-014 مربوطة)**.

### 2) المرشحون (§22 — الأربعة) والحرفية الحاكمة

Gitleaks · detect-secrets · TruffleHog (**"ضمن الاستخدام المصرح"**) · TLS configuration assessment tools — **"أي Secret يتم اكتشافه يجب التعامل معه كاحتمال تعرض حقيقي، وتقييم الحاجة إلى إلغائه أو تدويره وفق إجراء معتمد"** — متسقة حرفياً مع Secret Exposure خطر سلفي (§27 — D-111513) وCredential Leakage فئة الحوادث (D-111719) ودورة الأسرار (Revocation · D-111709 — لا flip) — **والجسد الحي**: **صفر أسرار فعلياً** (الفحص الآلي المستمر — قاعدة الصفر السلفية الحية — security-standards.md — وأمثلة .env آمنة ×3 — سلاسل CFG-006) — وصفر أدوات مسح مثبتة (§36) — والكشف عند التفعيل (Secret Scanning بملف الـPipeline — D-111801).

## الاعتماديات

[../security/secrets-management-specification.md](../security/secrets-management-specification.md) — D-111709 سلفاً · [../engineering/development-environment/configuration/secrets-management-architecture.md](../engineering/development-environment/configuration/secrets-management-architecture.md) — CFG-006 · قرار ADR-111816.

## معايير القبول

AC-18 (توثيق Secrets and Cryptographic Tests) — الحادية عشرية والمرشحون بالحرفية والجسد السلفي.

## المراجع

- [security-standards.md](../security/security-standards.md) — قاعدة الصفر · [penetration-testing-governance.md](penetration-testing-governance.md) — D-111819 · قرار ADR-111816.
