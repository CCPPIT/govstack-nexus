# مواصفات IaC الآمن — Secure IaC Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات IaC الآمن (D-111716 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111716 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق التعامل مع ملفات IaC باعتبارها جزءاً حساساً من النظام (§16) — بجرد فعلي.

## النطاق

الضوابط الثمانية · الأدوات الخمس · الدورة الثمانية.

## التفاصيل التقنية

### 1) ضوابط الأمن (§16.1 — الثمانية) والأدوات (§16.2 — الخمسة)

Static IaC Scanning · Secure Defaults · Policy as Code · Secrets Detection · Configuration Validation · Change Review · Drift Detection · Deployment Approval — والأدوات: Checkov (IaC Security Scanning) · tfsec (Terraform Security Scanning) · Trivy (Vulnerability and Misconfiguration Scanning) · OPA (Policy Engine) · Conftest (Policy Testing) + Sentinel (Policy as Code ضمن بيئات HashiCorp المدعومة) — **متسقة حرفياً مع الحوكمة الثمانية السلفية (ADR-111519 وD-111609 — Policy Validation وDrift Detection وApproval Before Apply — لا flip — الإثنا عشرية السلفية تغطي هذه الضوابط)**.

### 2) دورة أمن IaC (§16.3 — الثمانية)

IaC Change → Code Review → Static Validation → Security Scan → Policy Evaluation → Approval → Controlled Deployment → Post-deployment Verification — متسقة مع دورة التغيير السلفية (§21.1 — D-111618 — Approval Required وAudit Record) والنموذج الثماني للتجهيز (Approval Gate — D-111608).

### 3) الجسد

**صفر ملفات IaC فعلياً** (صفر *.tf — فحص آلي — §27: "تعديل ملفات IaC" و"تثبيت Terraform أو OpenTofu" خارج النطاق سلفاً) — والضوابط جاهزة عند التبنّي (Stage 3 — §29 سلف 11.1.16) — والفحص السلفي الحي (Secrets Detection نمطاً — قاعدة الصفر والفحص الآلي المستمر).

## الاعتماديات

[../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) — D-111609 سلفاً · [secrets-management-specification.md](secrets-management-specification.md) — D-111709 · قرار ADR-111717.

## معايير القبول

AC-18 (توثيق Secure IaC Requirements) — الثمانية والخمسة والدورة بالجرد.

## المراجع

- [../engineering/infrastructure/iac-state-management-policy.md](../engineering/infrastructure/iac-state-management-policy.md) — D-111611 · [vulnerability-management-plan.md](vulnerability-management-plan.md) — D-111715 · قرار ADR-111717.
