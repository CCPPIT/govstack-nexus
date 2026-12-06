# الهيكل المستهدف لأدلة بيئة التطوير (Target Directory Structure)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الهيكل المستهدف لأدلة بيئة التطوير |
| **معرف الوثيقة** | MVB-PH11.1-DEA-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

مراجعة الهيكل المستهدف (§16) — **"هذا تصور مستهدف. يجب مقارنته بالهيكل الموجود فعلياً قبل أي تعديل"** (§16 حرفياً) — بجدول مقارنة شامل — **لا إعادة هيكلة مصرح بها** (§21: Modifying Existing Repository Files محظور حرفياً).

## النطاق

شجرة §16 ومقابلتها بالجرد الفعلي الكامل — بما يتجاوزه فعلياً — وبغائبه.

## التفاصيل التقنية

### شجرة §16 المستهدفة (حرفياً)

```text
govstack-nexus/
+-- apps/ (web · docs-site · backend)
+-- packages/
+-- integrations/
+-- infrastructure/ (docker · development · ci)
+-- scripts/ (development · validation)
+-- docs/ (engineering: development-environment · devops)
+-- tests/
+-- .github/workflows/
```

### جدول المقارنة (المستهدف §16 مقابل الجرد الفعلي)

| المستهدف §16 | الفعلي (محقق) | الحكم |
|---|---|---|
| apps/web | apps/web (Next.js 15 · React 19 · Tailwind) | موجود |
| apps/docs-site | apps/docs-site | موجود |
| apps/backend | apps/backend (Django — 84 ملفاً · 45 وحدة) | موجود |
| packages/ | **تسع حزم**: api-client · api-contracts · design-system · eslint-config · i18n · shared-types · typescript-config · ui · utilities | موجود — **أدغن من المستهدف** |
| integrations/ | هيكل README موضعي (ai · external-providers · govstack — 27 ملفاً) — ملؤه مؤجل (D-38) | موجود كهيكل مؤجل |
| infrastructure/docker | docker-compose.yml + backend.Dockerfile + web.Dockerfile (+ .dockerignore جذري) | موجود |
| infrastructure/development | — | **غائب (لا حاجة معتمدة)** |
| infrastructure/ci | — | **غائب (CI يعيش في .github/workflows/ci.yml)** |
| scripts/development | setup-dev.ps1 · dev-up.ps1 · dev-commands.ps1 | موجود |
| scripts/validation | 27 مدقق مرحلي | موجود |
| docs/engineering/development-environment | **تنشأ بهذه المرحلة** (وثائق DEA-001..015) | ينشأ (وثائق حصراً) |
| docs/engineering/devops | 20 وثيقة DEV-DEL | موجود |
| tests/ | خمسة مجلدات معلنة (e2e · interoperability · security · performance · acceptance) بREADME موضعي | موجود (معلن — فارغ المزامير) |
| .github/workflows | ci.yml وحيداً | موجود |

### ما يتجاوز الفعلي شجرة §16 (أدغن — بلا حذف ولا نقل)

جذر مستوٍ إضافي: pnpm-workspace.yaml · turbo.json · **Makefile (ROOT-011)** · .env.example · .dockerignore · .editorconfig · .npmrc · .prettierignore · .prettierrc.json · CONTRIBUTING.md · SECURITY.md · LICENSE · CHANGELOG.md · **governance/** (policies · security · compliance · open-source) — وinfrastructure بأدلة إضافية (cache · database بinit/01-init.sql · environments بثلاث بيئات placeholder · monitoring · security · storage) — وscripts/database · scripts/release.

### القاعدة الحاكمة

الهيكل الفعلي **أدغن من التصور المستهدف** — لا حذف ولا نقل ولا إعادة تسمية مصرح بها — والدلائل الغائبة (infrastructure/development · infrastructure/ci) تنشأ بأدوارها عند الحاجة المعتمدة فقط (عرف DEV-DEL-018: "ليس أمراً بإنشاء") — وMonorepo Development Strategy (مرساة ADR-11107) تعتمد الهيكل القائم كما هو.

## الاعتماديات

[DEV-DEL-018 توثيق DevOps](../devops/devops-documentation.md) · ADR-11107 (استراتيجية Monorepo) · [pnpm-workspace.yaml](../../../pnpm-workspace.yaml) (REP-001/REP-005).

## معايير القبول

- **AC-13**: مراجعة Target Directory Structure — الجدول المقارن أعلاه بالجرد الفعلي.
- صفر إعادة هيكلة — عدد أدلة الجذر والبنية كما هي (§21 حرفياً).

## المراجع

1. [معمارية بيئة التطوير](development-environment-architecture.md) — DEA-001.
2. [الهيكل الموثق بسجل القرارات](../../architecture/repository/repository-decisions.md) — C-29/C-30.
