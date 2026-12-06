# تقرير تقييم الأدوات — Tool Evaluation Report

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الأدوات (CQ-011 — الخرج D-111111 · §6.1 و§7.1 و§7.3 و§13.2 و§14) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق تقييم أدوات الجودة بالنظامين (§6.1 · §7.1 · §7.3 · §13.2) وجرد التكوينات (§14) — بالحرفيتين: **"يجب اختيار الأدوات النهائية بعد Compatibility Audit، وعدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر"** و**"يجب أولاً اكتشاف الملفات الموجودة وتجنب استبدال أو تكرار الإعدادات الحالية"** — بجرد فعلي شامل.

## النطاق

السياق الواجهي · المرشحون الخلفيون · Pre-commit · الجرد · التوافق.

## التفاصيل التقنية

### 1) السياق الواجهي (§6.1 — بالجرد الفعلي)

TypeScript (Static Type Safety — منفذ strict) · ESLint (Linting — منفذ Flat Config) · Prettier (Formatting — منفذ .prettierrc.json) · TypeScript Compiler (Type Checking — منفذ tsc/turbo) · Vitest (Unit Testing — منفذ عبر turbo) · Playwright (E2E — **غير مثبت** — بقرار) — والفجوتان (Playwright وخط typecheck بالCI) بقراراتها.

### 2) المرشحون الخلفيون (§7.1 — بالتقييم الحرفي)

Ruff (**Primary Candidate** — Linting + Formatting + Import Sorting — **مثبت وفعال**: pyproject كاملة + CI منفذ) · mypy (Static Type Checking — **Candidate** — غير مثبت) · Pyright (**Alternative Candidate** — غير مثبت) · pytest (**Primary Candidate** — مثبت حي: 22 passed) · pytest-django (**Candidate** — مثبت) · Bandit (**Candidate** — غير مثبت) · pip-audit (**From Phase 11.1.10** — سلفي DEP-009 المرشح) — والحرفية: **"يجب اختيار الأدوات النهائية بعد Compatibility Audit، وعدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر"** — قاعدة الأداة-الواحدة قيد دائم (Ruff Primary لا يشاركه mypy/Pyright إلا بقرار مبرر — CQ-005).

### 3) مقارنة أدوات النوع (§7.3 — Evaluate/Evaluate)

mypy: Type Checking ✓ · Editor Available · Django "Requires suitable configuration/plugins where needed" · Pyright: ✓ · Strong VS Code integration · "Requires suitable configuration and stubs" — ومحددات القرار السبعة (Django compatibility · stubs · Existing codebase · Developer experience · CI execution time · False-positive rate · Maintainability) — والحكم: **Toolchain Selection: PENDING EVALUATION** (§22) — التجربة الممثلة على الكود الفعلي بعد البوابة.

### 4) Pre-commit (§13.2 — بالجرد الفعلي)

المرشحون (pre-commit · Husky · lint-staged) — **"اختيار الأدوات يجب أن يراعي الفصل بين بيئة JavaScript/TypeScript وبيئة Python"** — والجرد الفعلي: **pre-commit القائم منفذ فعلاً** بثلاثة مستودعات (pre-commit-hooks ×5 خطافات: trailing-whitespace · end-of-file-fixer · check-yaml · check-json · check-added-large-files + **ruff-pre-commit** (ruff · ruff-format) + **mirrors-prettier**) — يوفي الفصل (ruff لPython وprettier لJS بنفس الخطاف الموحد) — وقاعدة "عدم وضع اختبارات طويلة أو فحوصات ثقيلة داخل كل Commit" مطبقة (الخطافات سريعة — الاختبارات الحية بالCI حصراً) — وHusky/lint-staged غير مثبتة (فحص آلي — بقرار إن لزم).

### 5) جرد التكوينات (§14 — بالحرفية)

**"الملفات التالية أهداف محتملة، ولا يعني ذكرها أنها موجودة أو معتمدة"** — والجرد الفعلي المزدوج: **الموجود فعلاً**: backend/pyproject.toml ([tool.ruff] كاملة) · tsconfig.json (packages/typescript-config ×4 + apps/web) · eslint Flat (packages/eslint-config/index.js + apps/web/eslint.config.mjs) · .prettierrc.json + .prettierignore · .pre-commit-config.yaml · .github/workflows/ci.yml — **الغائب**: eslint.config.js الجذري (بديله Flat بالحزمة) · .gitleaks.toml · .semgrep/ · pull_request_template.md · CODEOWNERS — والحرفية: **"يجب أولاً اكتشاف الملفات الموجودة وتجنب استبدال أو تكرار الإعدادات الحالية"** — منفذة (هذا الجرد) — والإنشاءات بقرارات (§20).

### 6) التوافق (AC-16)

Compatibility Audit منفذ فعلياً بنمط البطارية: ruff + eslint + prettier + tsc + pytest + vitest تعمل معاً بلا تعارض (38 فاحصاً exit 0 · ruff نظيف · 22 passed) — وفصل المسؤوليات موثق (CQ-004 §4) — وConflicting Formatters (§19) معالج بالفصل.

## الاعتماديات

[type-safety-policy.md](type-safety-policy.md) — CQ-005 · [security-scanning-strategy.md](security-scanning-strategy.md) — CQ-006 · [../dependencies/package-manager-evaluation.md](../dependencies/package-manager-evaluation.md) — DEP-004 · قرارات ADR-111101..111110.

## معايير القبول

AC-16 (مراجعة التوافق بين الأدوات) — البطارية والفصل · AC-05/07/09 تقاطعات التقييم.

## المراجع

- [../../../../.pre-commit-config.yaml](../../../../.pre-commit-config.yaml) — الخطافات الحية · [../../../../apps/backend/pyproject.toml](../../../../apps/backend/pyproject.toml) — الأدوات الحية · قرارات ADR-111101..111110.
