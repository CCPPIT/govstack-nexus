# ADR-111105: استراتيجية تكوين Ruff (Ruff Configuration Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111105 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§7.2 مسؤوليات Ruff الخمس و§7.1 التقييم: **Primary Candidate** والحرفية: **"عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر"** — والجسد: [tool.ruff] كاملة بpyproject (line-length=160 "واسع لاستيعاب التعليقات العربية الإلزامية لكل سطر" · target py312 · extend-exclude migrations · format quote-double/space/docstring-code-format · lint select ["E", "F", "I", "N", "W"] · per-file-ignores settings F403/F405/F821/E402 "نمط Django القياسي") + ci.yml (ruff check · ruff format --check) + pre-commit (ruff-pre-commit) — و§20.

## بيان المشكلة (Problem)

أي استراتيجية Ruff تُعتمد فوق التكوين الكامل؟

## محددات القرار (Decision Drivers)

المسؤوليات الخمس (منفذة كلها) · الحرفية (لا تكرار وظيفي) · الجسد الحي (CI+pre-commit) · §20.

## البدائل (Options)

1. **Black/isort/Flake8 بالتوازي** — مرفوض: الحرفية صريحة — Ruff يجمع الوظائف الثلاث (§7.1: Linting + Formatting + Import Sorting).
2. **توسيع select (قواعد S/B/UP الآن)** — مرفوض: §20 (لا تعديل pyproject) — الامتداد بقرار.
3. **إعدادات منفصلة local/CI** — مرفوض: المسؤولية 5 ("توحيد الإعدادات بين Local Development وCI") — منفذة (نفس pyproject).

## القرار المقترح (Proposed Decision)

استراتيجية **Ruff-الأداة-الوحيدة**: Ruff Primary Candidate معتمداً نمطاً للوظائف الثلاث (lint + format + import sorting) — والتكوين القائمة (160/py312/E,F,I,N/W/الاستثناءات) معتمدة بلا تعديل — والتوحيد عبر pyproject الواحدة (Local=CI فعلاً) — وامتداد القواعد (الأمن بBandit بقرار منفصل — لا خلط) بقرارات معتمدة — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).

## العواقب (Consequences)

إيجابية: أداة واحدة سريعة — لا تضارب — الجسد حي فعلاً. سلبية: select محدود (E/F/I/N/W) — التوسع بقرار.

## المخاطر (Risks)

Too Many Lint Rules (§19) — select الحالي ضروري فقط.

## الأثر الأمني (Security Impact)

Bandit مرشح منفصل (CQ-006) — لا مزج أدوار الفحص.

## الأثر التشغيلي (Operational Impact)

ci.yml القائم (check + format --check) كما هو.

## الأثر على الاختبار (Testing Impact)

ruff لا يعدل السلوك — الحي 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-004](../engineering/development-environment/quality/static-analysis-strategy.md).
