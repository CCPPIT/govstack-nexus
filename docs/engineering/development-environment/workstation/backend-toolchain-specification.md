# مواصفة عتاد الواجهة الخلفية على المحطة (Backend Toolchain Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة عتاد الواجهة الخلفية |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

سلسلة عتاد الخلفية (§11) والقدرات الثماني — **"Python Dependency Manager" بحلقة السلسلة حرفياً (قرار uv/Poetry معلق)** — وType Checking خلفي فجوة مسجلة.

## النطاق

التصميم — **بلا تثبيت Python أو أدوات** (§23 حرفياً) — والسلسلة القائمة بقيودها المعلنة.

## التفاصيل التقنية

### السلسلة الحرفية (§11)

```text
Windows → Python → Virtual Environment → Python Dependency Manager → Django → Django REST Framework → pytest → Backend Validation
```

### الأدلة الفعلية لكل حلقة

Python (≥3.12 · CI 3.12) → **Virtual Environment** (python -m venv .venv — setup-dev.ps1 حرفياً · عزل Required §6.1) → **Python Dependency Manager** (venv+pip مؤقت-المعمار — uv/Poetry قرار معلق DERS-016) → Django (>=5.1,<5.3 — LTS 5.2) → DRF (>=3.15,<3.17) → pytest (+pytest-django — **22 حية**) → Backend Validation (ruff حي · Django checks بCI · فاحص طبقات).

### القدرات الثماني (§11 حرفياً — بالأدلة)

| القدرة | الدليل الفعلي / الحالة |
|---|---|
| Python Interpreter Selection | اختيار مفسر البيئة الافتراضية الموثق (venv) |
| Isolated Dependencies | pip install -e ".[dev]" بالعزل — قائم |
| Django Development Server | backend:dev = runserver 0.0.0.0:8000 — قائم |
| Django System Checks | manage.py check --settings=testing بCI — قائم |
| pytest | 22 اختباراً حياً |
| Debugging | launch.json مقترح غير منشأ (§7.3 — بلا إنشاء) |
| Type Checking | **فجوة مسجلة** — الأداة قرار مفتوح (DERS-005/016) |
| Database Connectivity | psycopg[binary]>=3.2,<4 + POSTGRES_HOST بenv — قائم |

### قواعد العزل المرتبطة

قواعد العزل الست الخلفية (DEA-004 §7.3) قاهرة — **"لا يتم تشغيل Database Migrations دون مراجعة وموافقة"** حرفياً — والاستهلاك ضمن [WSA-015](resource-management-specification.md).

## الاعتماديات

[ADR-11130 عتاد الخلفية](../../../decisions/ADR-11130-backend-toolchain.md) · [DERS-005 متطلبات الخلفية](../requirements/backend-requirements.md) (FR-BE-001..010) · [ADR-11105/11106](../../../decisions/ADR-11105-backend-runtime-strategy.md).

## معايير القبول

- **AC-10**: تحديد Backend Toolchain — السلسلة والقدرات الثماني أعلاه بالأدلة.
- صفر تثبيت — الأدوات الثلاث حصراً بpyproject (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [DERS-005 متطلبات الخلفية](../requirements/backend-requirements.md).
