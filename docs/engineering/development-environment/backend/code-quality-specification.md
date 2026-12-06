# مواصفة جودة كود الـBackend — Code Quality Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة جودة الكود (BE-015 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق بيئة جودة الكود (§17) — الأدوات الست والمعايير الثمانية — بجرد فعلي حي.

## النطاق

الأدوات المرشحة الست + معايير الجودة الثمانية — دون تثبيت أدوات جديدة (§25).

## التفاصيل التقنية

### 1) الأدوات الست — الوضع الفعلي

| الأداة | المسؤولية | الوضع |
|---|---|---|
| Ruff | Linting and Formatting | **قائمة كاملة** — ruff>=0.8,<1: ruff check + ruff format (بوابة CI + Makefile + pre-commit v0.8.4) |
| mypy | Static Type Checking | غير مثبتة — فجوة مسجلة (11.1.1) — قرار ADR-1373 Pending |
| Pyright | Type Analysis Alternative | غير مثبتة — مرشحة مع ADR-1373 |
| pytest | Testing | قائمة — 22 اختباراً حياً |
| Coverage | Test Coverage | غير مثبتة — مرشحة بقرار |
| pre-commit | Quality Hooks | **قائمة** — خطافا ruff + ruff-format (v0.8.4) + 5 خطافات عامة (v5.0.0) + prettier (v3.1.0، مستثنى docs) |

### 2) تكوين Ruff القائم (pyproject) — يوثق كما هو (§25)

line-length=160 ("واسع لاستيعاب التعليقات العربية الإلزامية لكل سطر") · target-version=py312 · extend-exclude=["migrations"] · format: quote double + space + docstring-code-format · lint.select=["E","F","I","N","W"] · per-file-ignores: config/settings/* (F403/F405/F821/E402 — نمط Django القياسي لوراثة الإعدادات).

### 3) معايير الجودة الثمانية (§17) — حالة كل معيار

| المعيار | الحالة |
|---|---|
| Naming Conventions | قائمة — قاعدة N بRuff + التعليق العربي الموحد |
| Type Hints | قائمة جزئياً — التلميحات بالوحدات المطبقة (-> str بhealth_tasks) — الإلزام الكامل بقرار ADR-1373 |
| Docstrings | قائمة — ترويسات الوحدات العربية الموحدة |
| Import Ordering | قائمة — قاعدة I بRuff |
| Exception Handling | قائمة — استثناءات domain + معالج DRF الموحد |
| Logging Standards | قائمة — منسق JSON الموحد (BE-013) |
| Code Complexity | مرشحة — قواعد C بRuff عند الاعتماد |
| Test Coverage Policy | **"Test Coverage Policy" معلقة** — بعد اعتماد Coverage بقرار |

### 4) البوابات الحية

ruff check . → ruff format --check . → pytest tests/unit -q (CI backend job) + pre-commit محلياً — "وسيلة مساعدة لا بديل عن CI" (عرف المرحلة 11).

## الاعتماديات

[testing-specification.md](testing-specification.md) · pyproject [tool.ruff*] · .pre-commit-config.yaml · قراري ADR-1372/1373.

## معايير القبول

AC-16 (استراتيجية الجودة معرفة) — الست + الثمانية بجرد فعلي حي.

## المراجع

- [backend-security-specification.md](backend-security-specification.md) — BE-016 · [developer-workflow.md](developer-workflow.md) — BE-017.
