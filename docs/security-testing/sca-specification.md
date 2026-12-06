# مواصفات تحليل المكونات — SCA Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات SCA (D-111810 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111810 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق تقييم مخاطر المكتبات والحزم الخارجية (§14) — بجرد فعلي.

## النطاق

النطاق الثلاثي · المتطلبات الثمانية · المرشحون السبعة.

## التفاصيل التقنية

### 1) النطاق (§14.1 — الثلاثي) والجسد الحي

Frontend Dependencies (npm · pnpm · Build Tools · UI Libraries · Runtime) — **والجسد الحي**: pnpm القفل المجمد (2946 سطراً — سلف REP-006) والحزم الحية (@nexus/* ×3) — Backend Dependencies (Python · Django · DRF · Drivers · Background Processing) — والـ84 py الحية وpyproject — Container Dependencies (Base Images · OS Packages · Runtime) — والصور المجمدة (node:20-alpine · python:3.12-slim — بلا بناء — §28 سلفاً).

### 2) المتطلبات (§14.2 — الثمانية) والمرشحون (§14.3 — السبعة)

اكتشاف CVEs · تقييم شدة الثغرات · تحديد Direct and Transitive Dependencies · التحقق من الإصدارات · مراجعة التراخيص · دعم SBOM · توثيق الاستثناءات · إعادة الفحص عند التحديث — والمرشحون: OSV-Scanner · Dependabot · Renovate · npm audit · pip-audit · Trivy · Grype — **متسقة حرفياً مع سلاسل السلف (OSV Scanner وTrivy بالأمن السلفي D-111513 · SBOM بقرار DEP-011 · مراجعة التراخيص DEP — لا flip — التقاطعات موثقة)** — والجسد: صفر SCA مثبتة (§36 — فحص آلي) والقفل المجمد نمط Dependency Integrity الحي.

## الاعتماديات

[../engineering/development-environment/dependencies/supply-chain-security-strategy.md](../engineering/development-environment/dependencies/supply-chain-security-strategy.md) — سلاسل DEP السلفية · [vulnerability-findings-register.md](vulnerability-findings-register.md) — D-111823 · قرار ADR-111808.

## معايير القبول

AC-11 (توثيق SCA Requirements) — الثلاثي والثمانية والسبعة بالجرد.

## المراجع

- [../../pnpm-lock.yaml](../../pnpm-lock.yaml) — القفل الحي · [container-security-test-specification.md](container-security-test-specification.md) — D-111816 · قرار ADR-111808.
