# متطلبات إدارة الاعتماديات (Dependency Management Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات إدارة الاعتماديات |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد متطلبات إدارة الاعتماديات للطرفين (§9) وحوكمة الإضافة (§9.3) — **"لا يجوز إضافة مكتبة دون"** البوابات الست (حرفياً).

## النطاق

المتطلبات الستة الأمامية والستة الخلفية والحوكمة الست — بالأدلة الفعلية — بلا مكتبة جديدة (§26 حرفياً).

## التفاصيل التقنية

### متطلبات الواجهة (§9.1 حرفياً — ستة)

| المتطلب | الدليل الفعلي |
|---|---|
| Explicit Versioning | قيود package.json المعلنة (next ^15.1 · react ^19 · ts ^5.7) |
| Lockfile | pnpm-lock.yaml — 2946 سطراً |
| Reproducible Installation | **pnpm install --frozen-lockfile بCI** (قائم حي) |
| Workspace Dependencies | pnpm-workspace.yaml (apps/* + packages/*) |
| Dependency Auditing | **فجوة مسجلة** (Dependency Security Checks — فحص CI الغائب §18) |
| Controlled Updates | سياسة الإصدارات DEV-DEL-004 (مسار الترقية بمراجعة توافق) |

### متطلبات الخلفية (§9.2 حرفياً — ستة)

| المتطلب | الدليل الفعلي |
|---|---|
| Isolated Virtual Environment | python -m venv + pip install -e ".[dev]" — قائم |
| Dependency Locking | **فجوة مسجلة** — قفل بايثون رهن قرار المدير (uv/Poetry — Pending Decision §3.1) |
| Development Dependencies | كتلة dev = [pytest · pytest-django · ruff] منفصلة حصراً |
| Production Dependencies | قائمة الإنتاج الأساسية منفصلة (Django · DRF · celery[redis] · redis · python-dotenv · psycopg) |
| Reproducible Installation | القيود المعلنة (>=,<) — القفل الكامل بعد قرار المدير |
| Security Auditing | **فجوة مسجلة** — الأداة تسبقها مراجعة توافق واعتماد |

### حوكمة الإضافة (§9.3 حرفياً — البوابات الست)

**لا يجوز إضافة مكتبة دون**: تحديد الحاجة · مراجعة الصيانة والدعم · مراجعة التوافق · مراجعة الترخيص · تقييم المخاطر الأمنية · **توثيق سبب الاختيار** — وتوثيق السبب يجري بالسجل المركزي (C/D أو ADR مستقبلي).

## الاعتماديات

[سياسة الاعتماديات DEV-DEL-006](../../devops/dependency-management-policy.md) · [ADR-11106 عزل بايثون](../../../decisions/ADR-11106-python-environment-isolation.md) · [ADR-1105 المدير المعلق](../../../decisions/ADR-1105-python-dependency-manager.md).

## معايير القبول

- **AC-07**: تحديد Dependency Management Requirements — الستة والستة والبوابات الست أعلاه.
- الفجوتان المسجلتان (Auditing · Locking الخلفي) بقراراتها المفتوحة — لا إضافة الآن (§26).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-016 القرارات المفتوحة](open-decisions-register.md).
