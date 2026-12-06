# معمارية التكامل المستمر (Continuous Integration Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية التكامل المستمر — خط CI |
| **معرف الوثيقة** | MVB-PH11-DEV-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

التحقق الآلي من كل Pull Request — بالخط الحرفي §13.1 والفحوص المطلوبة التسعة — **"يجب تحديد شروط نجاح كل Job قبل اعتماد Pipeline"** (حرفياً).

## النطاق

**الخط الحرفي §13.1:** Pull Request → Source Validation → Dependency Installation → Secret & Security Checks → Linting & Formatting → Type Checking → Unit Tests → Integration Tests → Build Validation → Architecture Checks → CI Result — **الفحوص التسعة المطلوبة حرفياً §13.1:** Frontend Lint · Frontend Typecheck · Frontend Tests · Frontend Build · Backend Lint · Backend Tests · Django Checks · API Contract Validation · Dependency Security Scan.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** [ci.yml](../../../.github/workflows/ci.yml) قائم (قرار D-06 المنفذ حرفياً) بثلاث مهام — **validate-structure**: 5 مدققين (هيكل · 10.1 · حدود workspace · حدود FSD · طبقات backend) — **backend**: تثبيت `pip install ".[dev]"` + ruff check + ruff format --check + `manage.py check` + pytest tests/unit — **frontend**: pnpm من packageManager + frozen-lockfile + format:check + lint + test + typecheck + build — **المحفزات**: push إلى main/develop + PR نحوهما (REP-004/D-06 حرفياً) — **المقابلة**: 8 من التسع قائمة فعلياً (Lintين · Typecheck · اختباران · Django Checks · Build · الفحص المعماري) — **الفجوتان المسجلتان (D-43)**: API Contract Validation (عقد /health قائم — التحقق الآلي يعتمد مع توسيع العقود) وDependency Security Scan (أداة-مرشحة) وIntegration Tests بالخط (تتطلب PostgreSQL — قرار ADR-10715-005) — **منصة CI**: GitHub Actions **مرشحة** (§3.1 حرفياً — ADR-1113) — الملف القائم تصميم-منصة لا اعتماد نهائي (D-43).

## الاعتماديات

[ci.yml](../../../.github/workflows/ci.yml) — الجسد · [DEV-013](cicd-strategy.md) — الحوكمة · [ADR-1113](../../decisions/ADR-1113-ci-platform-selection.md) · [ADR-1114](../../decisions/ADR-1114-ci-pipeline-architecture.md) · D-43.

## معايير القبول

- AC-12: معمارية CI مصممة (الخط + التسع + المقابلة الفعلية والفجوات).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §13 · ci.yml · D-43.
