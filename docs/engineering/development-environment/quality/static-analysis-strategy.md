# استراتيجية التحليل الساكن — Static Analysis Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التحليل الساكن (CQ-004 — الخرج D-111104 · §6.2 و§6.3 و§7.2) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق استراتيجية ESLint وPrettier وRuff (§6.2 · §6.3 · §7.2) — بالحرفية: **"لا يعني ذلك أن الملف موجود أو تم إنشاؤه"** — بجرد فعلي للتكوينات القائمة (وهي منفذة فعلاً — الجرد يؤكد وجودها).

## النطاق

ESLint · Prettier · Ruff · فصل المسؤوليات.

## التفاصيل التقنية

### 1) ESLint (§6.2) — والجسد القائم

المهام المقترحة (unused variables · suspicious patterns · consistent imports · React/Next rules · invalid hooks · accessibility plugins · project conventions) — والهدف المعلن eslint.config.js والحرفية: **"لا يعني ذلك أن الملف موجود أو تم إنشاؤه"** — والجرد الفعلي: **Flat Config قائمة فعلاً** — `packages/eslint-config/index.js` (tseslint.configs.recommended + no-unused-vars ["warn", {argsIgnorePattern: "^_"}] + consistent-type-imports + no-console ["warn", {allow: ["warn", "error"]}]) و`apps/web/eslint.config.mjs` يستهلك @nexus/eslint-config (REP-005) — والجسد أصدق من الهدف المعلن (موجود لا مجرد هدف) — والامتداد (React/Next rules · accessibility) بقرار ADR-111102 (§20).

### 2) Prettier (§6.3) — والجسد القائم

**"Prettier مسؤول عن Formatting وليس عن اكتشاف جميع الأخطاء البرمجية"** — والقواعد المقترحة الخمس (indentation · quotation · wrapping · trailing commas · across packages) — والجرد الفعلي: `.prettierrc.json` قائمة (printWidth 120 · tabWidth 2 · semi true · singleQuote false · trailingComma "all" · arrowParens "always" · endOfLine "lf" · proseWrap "preserve") + `.prettierignore` قائمة + ci.yml يشغل `pnpm format:check` — والهدف المعلن .prettierrc — الاسم الفعلي .prettierrc.json (الجرد يوثق الفعل لا الافتراض).

### 3) Ruff (§7.2) — والجسد القائم الكامل

المسؤوليات الخمس (قواعد Linting · Formatting · Import Sorting · استثناء المولدات · توحيد Local/CI) — **"Proposed configuration target: backend/pyproject.toml"** — والجرد الفعلي: `[tool.ruff]` كاملة بpyproject: **line-length = 160** ("واسع لاستيعاب التعليقات العربية الإلزامية لكل سطر") · **target-version = "py312"** · **extend-exclude = ["migrations"]** · `[tool.ruff.format]` (quote-style = "double" · indent-style = "space" · docstring-code-format = true) · `[tool.ruff.lint]` **select = ["E", "F", "I", "N", "W"]** · `[tool.ruff.lint.per-file-ignores]` ("config/settings/*" = F403/F405/F821/E402 — "نمط Django القياسي: وراثة الإعدادات عبر import *") — والتوحيد Local/CI منفذ فعلاً (ci.yml: `ruff check .` + `ruff format --check .` — والفاحص المحلي نفس الإعدادات).

### 4) فصل المسؤوليات (§6.3 الختامية)

**"يجب تجنب تداخل مسؤوليات ESLint وPrettier، بحيث تكون قواعد التنسيق لدى Prettier وقواعد جودة الكود لدى ESLint قدر الإمكان"** — والجسد يطبقها: ruff-format لPython وPrettier لJS/TS/JSON/YAML وESLint جودة حصراً (لا قواعد تنسيق بها) — والقواعد الضرورية فقط (§19 Too Many Lint Rules).

## الاعتماديات

[type-safety-policy.md](type-safety-policy.md) — CQ-005 · [tool-evaluation-report.md](tool-evaluation-report.md) — CQ-011 · قرارات ADR-111102/111103/111105.

## معايير القبول

AC-04 (توثيق ESLint Strategy) — القائمة والمهام بالجسد · AC-05 (توثيق Prettier Strategy) — الاسم الفعلي والقواعد · AC-07 (توثيق Ruff Strategy) — الإعدادات الكاملة.

## المراجع

- [../../../../apps/backend/pyproject.toml](../../../../apps/backend/pyproject.toml) — الإعدادات الحية · [../../../../packages/eslint-config/index.js](../../../../packages/eslint-config/index.js) — Flat Config · قرارات ADR-111102/111103/111105.
