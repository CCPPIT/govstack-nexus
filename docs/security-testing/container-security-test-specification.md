# مواصفات اختبار أمن الحاويات والصور — Container & Image Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن الحاويات (D-111816 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111816 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق فحص صور الحاويات وإعداداتها "إذا تم اعتماد Docker أو Containers" (§20) — بجرد فعلي.

## النطاق

المجالات العشرية · المرشحون الخمسة · الحرفية.

## التفاصيل التقنية

### 1) مجالات الاختبار (§20 — العشرية)

Base Image Vulnerabilities · OS Package Vulnerabilities · Unnecessary Packages · Non-root Execution · Image Provenance · Secrets in Image Layers · Excessive Privileges · Container Configuration · Runtime Security · Image Signing — **متسقة حرفياً مع متطلبات الصور السلفية (Non-Root Execution · No Embedded Secrets · Image Vulnerability Scanning · Signing Assessment — §8.2 — D-111504 — لا flip — التقاطعات موثقة)**.

### 2) المرشحون (§20 — الخمسة) والحرفية

Trivy · Grype · Syft (SBOM) · Dockle · Cosign (التوقيع) — **"لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"** — **والجسد الفعلي الدقيق**: الصور **غير مبنية فعلاً** (صفر Images — سلف 11.1.15 المجمد — فحص آلي) — Dockerfiles ×2 القائمان المجمدان (node:20-alpine · python:3.12-slim — Minimal Base Images متحققة فعلاً بنمطاً) — وصفر أدوات فحص مثبتة (§36 — Trivy/Cosign بقراراتها السلفية — لا flip) — والفحص عند أول بناء فعلي (Stage 2 سلفاً — بقراره).

## الاعتماديات

[../engineering/development-environment/cicd/container-image-strategy.md](../engineering/development-environment/cicd/container-image-strategy.md) — D-111504 سلفاً · [sca-specification.md](sca-specification.md) — D-111810 · قرار ADR-111814.

## معايير القبول

AC-17 (توثيق Container and IaC Security Tests — الحاويات) — العشرية والخمسة بالجرد الدقيق.

## المراجع

- [../../infrastructure/docker/](../../infrastructure/docker/) — الحي المجمد · [iac-security-test-specification.md](iac-security-test-specification.md) — D-111817 · قرار ADR-111814.
