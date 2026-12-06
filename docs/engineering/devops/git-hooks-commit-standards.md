# معايير خطافات Git وجودة الالتزامات (Git Hooks & Commit Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معايير خطافات Git وجودة الالتزامات |
| **معرف الوثيقة** | MVB-PH11-DEV-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

قواعد قبل قبول التغييرات — **"Git Hooks وسيلة مساعدة وليست بديلاً عن CI"** (حرفياً §12) — بالالتزام بConventional Commits.

## النطاق

**المطلوب السبعة حرفياً §12:** فحوص Pre-commit · التحقق من رسالة الالتزام · Linting · Formatting · Type Checking عند ملاءمته · كشف الأسرار · تنفيذ الاختبارات وفق سياسة متفق عليها — **أمثلة Conventional Commits الحرفية §12:** `feat:` · `fix:` · `refactor:` · `test:` · `docs:` · `chore:`.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** [.pre-commit-config.yaml](../../../.pre-commit-config.yaml) قائم — خطافات عامة (trailing-whitespace · end-of-file-fixer · check-yaml · check-json · check-added-large-files) + خطافا ruff وruff-format (v0.8.4 مثبت) + خطاف prettier (v3.1.0 — باستثناء ملفات Markdown العربية وفق قرار D-09 الموثق حرفياً) — التثبيت المحلي: `pip install pre-commit && pre-commit install` (توثيقاً برأس الملف) — **الفجوات المسجلة (D-43)**: التحقق من رسالة الالتزام (Conventional Commits validator) وكشف الأسرار بالخطاف وتنفيذ الاختبارات المحلي — خطافات-مرشحة تعتمد بقرار أدوات — التحقق الحالي لهما بالCI والمدققين — **لا تعديل ملف pre-commit القائم** (§25 — D-43).

## الاعتماديات

[.pre-commit-config.yaml](../../../.pre-commit-config.yaml) — الجسد · [ci.yml](../../../.github/workflows/ci.yml) — البديل الأول · [ADR-1112](../../decisions/ADR-1112-git-hooks-strategy.md) · D-43.

## معايير القبول

- AC-11: سير عمل Git محدد (السبعة + Conventional Commits + حرفية عدم-الاستبدال).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §12 · pre-commit-config · D-43.
