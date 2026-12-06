# مواصفات تحليل الكود الساكن — SAST Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات SAST (D-111808 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111808 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق تحليل الكود بحثاً عن أنماط الثغرات (§12) — والحرفية الحاكمة: **"الأداة لا تضمن اكتشاف جميع الثغرات، ويجب تقييم النتائج يدوياً"** — بجرد فعلي.

## النطاق

تحليل الواجهة والخلفية · المرشحون الخمسة · الجسد الحي.

## التفاصيل التقنية

### 1) تحليل الواجهة (§12.1) والخلفية (§12.2)

Frontend: Next.js Application · React Components · Server Actions · API Client · Authentication Logic · File Upload Interfaces · Environment Variable Usage — ومخاطرها (Sensitive Data Exposure · Unsafe Rendering · Insecure Client-Side Authorization Assumptions · Accidental Secret Exposure) — Backend: Django Applications · DRF · Serializers · Views · Permissions · Authentication · ORM Queries · File Handling · Background Tasks · External Integrations — ومخاطرها (SQL Injection · Broken Access Control · Insecure Deserialization · Unsafe File Handling · SSRF · Insecure Configuration).

### 2) المرشحون (§12.3 — الخمسة) والحرفية

| Tool | Purpose |
|---|---|
| Semgrep | Static Code Analysis |
| Bandit | Python Security Linting |
| CodeQL | Semantic Code Analysis |
| Ruff | Python Linting and Code Quality |
| ESLint | JavaScript/TypeScript Code Analysis |

— **"الأداة لا تضمن اكتشاف جميع الثغرات، ويجب تقييم النتائج يدوياً"** — **والجسد الحي (الجرد الدقيق)**: **ruff مثبت وحي فعلاً** (المرشح الوحيد العاملة — يفحص apps آلياً بكل بطارية — "All checks passed!") بدور الجودة السلفي (نمطاً — تجديد دورها الأمني بقرار ADR-111806) وESLint بحزمة الواجهة الحية (سلف التوحيد — نمطاً) — و**صفر semgrep/bandit/CodeQL مثبتة** (§36: "تثبيت أدوات أمنية" خارج النطاق — فحص آلي) — والسلاسل السلفية (سلاسل الأمن CI — D-111414 — SAST ضمن الضوابط العشرة — لا flip).

## الاعتماديات

[security-testing-strategy.md](security-testing-strategy.md) — D-111801 · [../engineering/development-environment/quality/](../engineering/development-environment/quality/) — سلاسل الجودة السلفية · قرار ADR-111806.

## معايير القبول

AC-09 (توثيق SAST Requirements) — المخاطر والخمسة بالحرفية والجرد الدقيق.

## المراجع

- [../../apps/backend/](../../apps/backend/) — الحي 84py · [sca-specification.md](sca-specification.md) — D-111810 · قرار ADR-111806.
