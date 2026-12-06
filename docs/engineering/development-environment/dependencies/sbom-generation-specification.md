# مواصفة توليد SBOM — SBOM Generation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة SBOM (DEP-011 — الخرج DEP-D11 · §13) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق مواصفة Software Bill of Materials (§13) — المعياران والمعمارية والمعلومات الثمانية وسياسة التوليد الخماسية — بجرد فعلي للغياب.

## النطاق

المعياران · المعمارية · المعلومات · السياسة · الحالة.

## التفاصيل التقنية

### 1) التعريف والفوائد (§13)

**SBOM تعني Software Bill of Materials** — قائمة منظمة بمكونات البرمجيات — وفوائدها الست: معرفة الاعتماديات · تحديد المتأثر بثغرة · دعم التدقيق الأمني · دعم الامتثال · توثيق سلسلة التوريد · تحليل المخاطر.

### 2) المعياران (§13.1)

SPDX (Standard for Software Package Data Exchange) · CycloneDX (SBOM and Supply Chain Security Standard) — والحرفية: **"يمكن تقييم المعيارين واختيار ما يناسب متطلبات المشروع"** — والاختيار بقرار ADR-11221 معلق بالبوابة (§26: نشر SBOM فعلي محظور).

### 3) معمارية SBOM (§13.2)

Frontend Dependencies → Frontend SBOM · Backend Dependencies → Backend SBOM · Container Components → Container SBOM → **Combined Software Inventory** → Security and Compliance Review — والجسد: المدخلات الثلاثة جاهزة بنيوياً (pnpm-lock للواجهة · pyproject للخلفية · Dockerfiles/compose للحاويات المعلنة) — والملفات الفعلية **صفر** (فحص آلي: لا *.spdx ولا *.cdx — §26).

### 4) معلومات المكون (§13.3 — الثمانية)

Component Name · Version · Package Identifier · Supplier · License · Dependency Relationships · Package Integrity Information · Source Reference — بحسب المعيار المختار — والمعلومات متقاطعة مع حقول السجل (DEP-016).

### 5) سياسة التوليد (§13.4 — الخماسية)

توليد SBOM عند نقاط بناء محددة · ربطها بإصدار التطبيق · حفظها ضمن Release Artifacts · تحديثها عند تغير الاعتماديات · فحصها بحثاً عن مكونات معرضة للخطر — والتنفيذ بقرار معتمد (نقاط البناء بالCI المستقبلية — DEP-015).

## الاعتماديات

[dependency-inventory-specification.md](dependency-inventory-specification.md) — DEP-016 · [supply-chain-security-strategy.md](supply-chain-security-strategy.md) — DEP-008 · قرار ADR-11221.

## معايير القبول

AC-10 (اختيار SBOM Standard) — المعياران والمعمارية والسياسة بقرار معلق.

## المراجع

- [dependency-readiness-report.md](dependency-readiness-report.md) — بند §27 (اختيار SBOM Standard) · [ci-dependency-quality-gates.md](ci-dependency-quality-gates.md) — DEP-015.
