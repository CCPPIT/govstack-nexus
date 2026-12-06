# استراتيجية اعتماديات Python — Python Dependency Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية Python (DEP-003 — الخرج DEP-D03 · §6) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق استراتيجية اعتماديات Python (§6) — المرشحين الخمسة والمعايير التسعة والفئات والقواعد الثمانية — بالحرفية: **"هذه البنية توضيحية؛ ويجب اختيار أسلوب واحد متسق لإدارة الاعتماديات، وعدم الجمع بين عدة أنظمة Locking دون سبب"** — بجرد فعلي للمنظومة القائمة.

## النطاق

المرشحون · المعايير · البنية · الفئات · القواعد · الفجوة.

## التفاصيل التقنية

### 1) الأدوات المرشحة (§6.1 — بالتقييم الحرفي)

pip (Package Installation — Standard) · venv (Virtual Environments — Python Standard) · Poetry (Dependency and Project Management — Candidate) · uv (Fast Python Package and Project Management — Candidate) · pip-tools (Requirements Locking and Compilation — Candidate) — والحرفية الحاكمة: **"لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow"** — والتقييم الموثق: [package-manager-evaluation.md](package-manager-evaluation.md) — والجسد الحالي: pip + venv (المعياران القياسيان المنفذان — virtual-environment-specification BE سلفاً) بلا أداة locking معتمدة.

### 2) معايير التقييم (§6.2 — التسعة)

Windows Compatibility (High) · Lockfile Support (High) · Reproducible Installation (**Critical**) · Python Version Management (High) · Dependency Resolution (**Critical**) · Django Compatibility (**Critical**) · CI Integration (High) · Docker Compatibility (High) · Team Adoption (Medium) · Documentation Quality (High) — والجسد الحالي يوفي Windows Compatibility وTeam Adoption (venv موثق عربياً بالسلاسل) — وLockfile Support/Reproducibility فجوتها بقرار ADR-11214.

### 3) بنية المشروع (§6.3 — بالحرفية) والفجوة

المقترح: backend/ بpyproject.toml + requirements/{base · development · testing · production}.txt + config + modules + tests — **"هذه البنية توضيحية؛ ويجب اختيار أسلوب واحد متسق لإدارة الاعتماديات، وعدم الجمع بين عدة أنظمة Locking دون سبب"** — والجسد الفعلي: `apps/backend/pyproject.toml` وحدها (الاعتماديات ×6 + dev trio ×3 — مجمدة) **بلا requirements/ ولا Python Lockfile** (فجوة §8.1 الموثقة — الدقة عبر pyproject الحساسة + venv) — والإنشاء (أي أسلوب) بقرار معتمد (§26: تثبيت Python Dependency Manager وإنشاء Lockfiles محظور).

### 4) فئات الاعتماديات (§6.4 — بالجسد)

Production (Django · Django REST Framework · PostgreSQL Driver — **المنفذ**: Django>=5.1,<5.3 · djangorestframework>=3.15,<3.17 · psycopg[binary]>=3.2,<4 · celery[redis]>=5.4,<6 · redis>=5.0,<7 · python-dotenv>=1.0,<2 — الست المجمدة) · Development (pytest · pytest-django · Ruff — **المنفذ**: الثلاثي pytest>=8.3,<9 · pytest-django>=4.9,<5 · ruff>=0.8,<1 — وmypy/Pyright وCoverage **ليست مثبتة**) · Testing (Test Frameworks · Mocking — pytest-harness القائم بالسلاسل).

### 5) القواعد الثمانية (§6.5) مقابل الجسد

| القاعدة | الحالة |
|---|---|
| فصل Production عن Development | منفذ — pyproject: كتلتا deps وdev منفصلتان |
| استخدام Virtual Environment | منفذ — venv موثق (BE سلسلة virtualenv) |
| تحديد Python Runtime Compatibility | منفذ — 3.12 CI + requires-python بالpyproject |
| توثيق الإصدارات | منفذ — نطاقات محددة مجمدة |
| اعتماد Locking Strategy | **فجوة** — بقرار ADR-11214 |
| منع التثبيت على مستوى النظام | منفذ — venv حصراً |
| فحص الحزم قبل الإضافة | معيار §9 بقرار — لا إضافات الآن |
| مراجعة قبل تحديث Django | قاعدة تغيير — لا تحديثات (§26) |

## الاعتماديات

[package-manager-evaluation.md](package-manager-evaluation.md) — DEP-004 · [lockfile-governance-policy.md](lockfile-governance-policy.md) — DEP-006 · [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE السلف · قرار ADR-11212/11214.

## معايير القبول

AC-03 (تقييم Python Package Managers) — المرشحون والمعايير والفجوة بالحرفية.

## المراجع

- [../../../../apps/backend/pyproject.toml](../../../../apps/backend/pyproject.toml) — الست والثلاثي المجمدة · [../backend/virtual-environment-specification.md](../backend/virtual-environment-specification.md) — BE.
