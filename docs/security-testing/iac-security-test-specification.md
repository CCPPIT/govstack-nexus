# مواصفات اختبار أمن البنية ككود — IaC Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن IaC (D-111817 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111817 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق اختبار ملفات البنية التحتية "قبل السماح بتطبيقها" (§21) — بجرد فعلي.

## النطاق

الطبقات الثمانية · المرشحون الخمسة · الجسد.

## التفاصيل التقنية

### 1) طبقات التحقق (§21 — الثمانية)

Syntax Validation · Schema Validation · Static Security Scanning · Policy as Code · Secret Detection · Plan Review · Deployment Approval · Post-Deployment Verification — **متسقة حرفياً مع سلاسل السلف (Policy Validation وPlan Review وDrift — الحوكمة الثمانية ADR-111519 وD-111609 · Approval Before Apply · ضوابط IaC الآمنة الثمانية — D-111716 — لا flip — الإطارات متكاملة موثقة)**.

### 2) المرشحون (§21 — الخمسة) والجسد

Checkov · Trivy · Conftest · OPA · Terraform Validation Tools — **والجسد الحي**: **صفر ملفات IaC فعلياً** (صفر *.tf — فحص آلي — §36: "تعديل ملفات IaC" خارج النطاق — سلف 11.1.16 المجمد) — والطبقات إطار قبول أول ملف مستقبلي (Stage 3 — §29 سلفاً — بقرار التبنّي ADR-111611) — وصفر أدوات مثبتة — والسيناريو المرتبط (ST-012 Insecure IaC configuration detected → Deployment gate triggered — "مقترحة").

## الاعتماديات

[../security/secure-iac-specification.md](../security/secure-iac-specification.md) — D-111716 سلفاً · [../engineering/infrastructure/iac-architecture.md](../engineering/infrastructure/iac-architecture.md) — D-111609 · قرار ADR-111815.

## معايير القبول

AC-17 (توثيق Container and IaC Security Tests — IaC) — الثمانية والخمسة بالجرد.

## المراجع

- [../engineering/infrastructure/iac-state-management-policy.md](../engineering/infrastructure/iac-state-management-policy.md) — State سلفاً · [secrets-cryptographic-test-specification.md](secrets-cryptographic-test-specification.md) — D-111818 · قرار ADR-111815.
