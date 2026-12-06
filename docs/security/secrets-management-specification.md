# مواصفات إدارة الأسرار — Secrets Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الأسرار (D-111709 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111709 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق إدارة الأسرار (§10) — بالحرفيات الحاكمة: **"Never Commit Secrets to Git"** و**"لا يُعتبر تخزين الأسرار في Kubernetes Secrets وحده ضماناً كافياً لحمايتها"** — بجرد فعلي.

## النطاق

المبادئ الثمانية · دورة الحياة الثمانية · المرشحون الأربعة · الفصل · الحوكمة.

## التفاصيل التقنية

### 1) المبادئ (§10.1 — الثمانية) والدورة (§10.2 — الثمانية)

**"Never Hardcode Secrets"** · **"Never Commit Secrets to Git"** · **"Never Expose Secrets to Frontend"** · **"Use Centralized Secrets Management"** · **"Apply Least Privilege"** · **"Rotate Secrets"** · **"Audit Secret Access"** · **"Separate Secrets by Environment"** — والدورة: Secret Creation → Secure Storage → Access Authorization → Secret Retrieval → Controlled Usage → Rotation → Revocation / Expiration → Secure Disposal.

### 2) المرشحون (§10.3 — الأربعة) والحرفية

HashiCorp Vault · OpenBao · Cloud Secrets Manager · Kubernetes Secrets — **"مع الحاجة إلى حماية إضافية"** — **والحرفية الحاكمة: "لا يُعتبر تخزين الأسرار في Kubernetes Secrets وحده ضماناً كافياً لحمايتها"** — **والجسد الحي**: صفر Secrets Manager مثبت (لا Vault ولا OpenBao — فحص آلي — §27: "إنشاء Vault أو Secrets Manager" خارج النطاق) وصفر Kubernetes أصلاً — والقوالب الثلاث آمنة حية (سلف CFG).

### 3) الفصل (§10.4) والحوكمة (§10.5) والجسد السلفي

**"يجب منع إعادة استخدام Production Secrets في Development أو Testing"** — متسقة حرفياً مع حرفية §10.3 سلف 11.1.15 ("يجب منع استخدام Production Credentials في بيئات Development أو Testing" — لا flip) — والحوكمة الثمانية: Secret Owner · Classification · Authorized Consumers · Rotation Policy · Expiration Policy · Revocation Procedure · Audit Requirements · Emergency Recovery Procedure — **والجسد السلفي الممتد**: قاعدة الصفر المطلقة بالمرحلة 10 ("لا سر داخل Git أبداً" — security-standards.md الحي) و"No Secrets in Git" السلفي (D-111514) والفحص الآلي المستمر (صفر أسرار).

## الاعتماديات

[../engineering/development-environment/configuration/secrets-management-architecture.md](../engineering/development-environment/configuration/secrets-management-architecture.md) — CFG-006 سلفاً · [../engineering/devops/secrets-management-specification.md](../engineering/devops/secrets-management-specification.md) — سلف DevOps · قرار ADR-111709 وADR-111710.

## معايير القبول

AC-11 (توثيق Secrets Lifecycle) — الثمانية والدورة والمرشحون بالحرفية والجسد السلفي.

## المراجع

- [security-standards.md](security-standards.md) — قاعدة الصفر سلفاً · [../../infrastructure/environments/](../../infrastructure/environments/) — القوالب الحية · قرارا ADR-111709 وADR-111710.
