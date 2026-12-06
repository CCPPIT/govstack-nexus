# مواصفة سجل الاعتماديات — Dependency Inventory Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل الاعتماديات (DEP-016 — الخرج DEP-D16 · §19 و§20) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق السجل المركزي لمكونات البرمجيات (§19) — الحقول الاثنا عشر والقائمة التوضيحية — بالحرفية: **"هذه قائمة توضيحية مبنية على Stack المشروع المقترح وليست جرداً لاعتماديات موجودة فعلياً"** — مع أدوار الحوكمة (§20).

## النطاق

الحقول · القائمة التوضيحية · الجسد الفعلي · الأدوار.

## التفاصيل التقنية

### 1) حقول السجل (§19.1 — الاثنا عشر)

Package Name · Ecosystem (JavaScript / Python / Other) · Version · Dependency Type (Direct / Transitive) · Purpose · License · Source Registry · Maintainer · Security Status · Approval Status · Last Reviewed — القالب الموحد لأي مدخل.

### 2) القائمة التوضيحية (§19.2) مقابل الجسد الفعلي

المواصفة تعرض (Next.js · React · TypeScript · Django · DRF · pytest) بالحالة Proposed — والحرفية: **"هذه قائمة توضيحية مبنية على Stack المشروع المقترح وليست جرداً لاعتماديات موجوداً فعلياً"** — والجسد الفعلي **أدق من القائمة**: الاعتماديات المباشرة مثبتة ومجمدة ومفحوصة آلياً — JS: root devDeps ×3 (turbo ^2.3.3 · prettier ^3.4.2 · vitest ^3.0.0) + web deps ×9 (next · react · react-dom + @nexus ×6) + web devDeps ×8 (typescript · @types ×3 · eslint · @nexus/eslint-config · tailwindcss · @tailwindcss/postcss) — Python: الست المجمدة + الثلاثي — والقفل يحسم الـTransitive كاملاً (2946 سطراً) — والسجل الفعلي المستقبلي يوثق كل مدخل بالحقول الاثني عشر.

### 3) علاقة السجل بالمنظومات

السجل امتداد توثيقي فوق القفل (لا بديل عنه) — وحقوله تغذي SBOM (DEP-011 — المعلومات الثمانية) وقائمة التراخيص (DEP-010 — متطلب الحفظ) — والفحص الآلي يجمّد الأعداد المجمدة حالياً (الجذر ×3 · web ×17 · Python ×9) ويكشف أي انزياح عنها (نمط فاحصات المراحل).

### 4) أدوار الصيانة (§20 — الستة)

Developer · Technical Lead · Architecture Reviewer · Security Reviewer · License Reviewer · Release Manager — و**"في الفرق الصغيرة يمكن أن يؤدي الشخص نفسه أكثر من دور، لكن يجب ألا تختفي مسؤولية المراجعة والتوثيق"** — والسجل يوثق Maintainer وApproval Status وLast Reviewed لكل مدخل.

## الاعتماديات

[dependency-approval-checklist.md](dependency-approval-checklist.md) — DEP-007 · [license-compliance-policy.md](license-compliance-policy.md) — DEP-010 · [sbom-generation-specification.md](sbom-generation-specification.md) — DEP-011 · قرار ADR-11217.

## معايير القبول

AC-14 (توثيق Dependency Inventory) — الحقول والقائمة بالحرفية والجسد الفعلي.

## المراجع

- [../../../../package.json](../../../../package.json) و[../../../../pnpm-lock.yaml](../../../../pnpm-lock.yaml) — الجرد الفعلي · [dependency-readiness-report.md](dependency-readiness-report.md) — بند §27.
