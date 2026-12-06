# مواصفة بيئة الواجهة الخلفية (Backend Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة الواجهة الخلفية |
| **معرف الوثيقة** | MVB-PH11.1-DEA-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق معمارية بيئة تطوير الواجهة الخلفية (§7) بعزل الطبقات الأربع وقواعدها الست — والمرحلة تحدد المعمارية ولا تنفذ ميزات.

## النطاق

مسكن apps/backend (Django Modular Monolith — ADR-0002/adr-0003) بـ45 وحدة منظمة و84 ملفاً بايثونياً كما هي — بلا اعتمادية جديدة ولا ترحيل جديد (§21).

## التفاصيل التقنية

### شجرة البيئة (§7.1 حرفياً)

```text
Backend Development Environment
+-- Python Runtime
+-- Virtual Environment
+-- Python Package Manager (Pending Decision — uv / Poetry)
+-- Django + Django REST Framework
+-- Domain Layer → Application Layer → Infrastructure Layer → Presentation Layer
+-- Backend Testing (pytest)
```

### الأدلة الفعلية (Repository Inspection)

**الطبقات الأربع قائمة فعلاً** بmodules/identity_access (domain/application/infrastructure/presentation — 45 ملفاً) · pyproject.toml بقيود معلنة: Django>=5.1,<5.3 (LTS 5.2) · djangorestframework>=3.15,<3.17 · celery[redis]>=5.4,<6 · psycopg[binary]>=3.2,<4 · أدوات التطوير الثلاث (pytest>=8.3,<9 · pytest-django>=4.9,<5 · ruff>=0.8,<1) حصراً · **البيئة الافتراضية المعزولة لكل مستنسخة** (python -m venv + pip install -e ".[dev]") — بلا uv.lock/poetry.lock (المدير قرار معلق §3) · 22 اختباراً حياً (pytest) · backend:test = `cd apps/backend && python -m pytest tests/unit -q` (package.json حرفياً).

### المسؤوليات (§7.2 حرفياً — تسع)

Domain Logic · Application Use Cases · Business Rules · Persistence · API Services · Authentication Integration · Authorization · External Adapters · Background Processing **when required** — والتنفيذ الفعلي القائم: خدمة التسجيل بمسار /api/v1/identity/ (سجلات BIR) والبقية بنية مقترحة.

### قواعد العزل الست (§7.3 حرفياً)

1. **Python dependencies مستقلة عن JavaScript dependencies** (pyproject.toml منفصل عن package.json — Dependency Isolation §2).
2. **Domain Layer لا يعتمد على Django ORM** — والتحقق الحي: اختبارا المعمارية (test_layer_boundaries · test_module_graph) يمران وفاحص الطبقات صفر مخالفات ونقاء المجال مدقق (صفر django/Mapper/Transaction بمجلد domain).
3. **Application Layer ينفذ Use Cases** (register_user النمط القائم).
4. **Infrastructure Layer يحتوي تفاصيل التخزين والتكامل** (persistence بموديلات وMapper وترحيل وحيد).
5. **Presentation Layer يتعامل مع HTTP وDRF** (serializers/views/urls).
6. **لا يتم تشغيل Database Migrations دون مراجعة وموافقة** — والفعلي: ترحيل وحيد 0001_initial كما هو (§21: Creating Migrations محظورة).

## الاعتماديات

[DEV-DEL-006 سياسة الاعتماديات](../devops/dependency-management-policy.md) · [DEV-DEL-009 بيئة الاختبار](../devops/testing-environment-specification.md) · ADR-11105 (استراتيجية بيئة الخلفية) · ADR-11106 (عزل بيئة Python) · ADR-1105 (مدير بايثون — القرار المعلق).

## معايير القبول

- **AC-04**: تحديد Backend Environment — الشجرة والمسؤوليات التسع وقواعد العزل الست أعلاه.
- 45 وحدة و84 ملفاً وترحيل وحيد و22 اختباراً — كلها كما هي (§21 حرفياً).

## المراجع

1. [معمارية بيئة التطوير](development-environment-architecture.md) — DEA-001.
2. [ADR-11105 Backend Runtime Strategy](../../decisions/ADR-11105-backend-runtime-strategy.md).
