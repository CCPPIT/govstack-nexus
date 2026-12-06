# مواصفة إدارة الاعتماديات — Dependency Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة إدارة الاعتماديات (BE-004 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تصميم حوكمة اعتماديات Python (§7) — **Dependency Management: PENDING DECISION (§1)** — دون تثبيت (§25: Dependency Installation NOT AUTHORIZED).

## النطاق

المتطلبات §7.1 السبعة + تقييم الأدوات §7.2 + الفئات §7.3 + الحوكمة §7.4 — بجرد فعلي لpyproject القائم.

## التفاصيل التقنية

### 1) المتطلبات السبعة (§7.1) — حالة كل متطلب

| المتطلب | الحالة الفعلية |
|---|---|
| Reproducible Installation | قائمة جزئياً — قيود نطاقات (Django>=5.1,<5.3 · DRF>=3.15,<3.17) + CI pip install ".[dev]" |
| Dependency Locking | **فجوة مسجلة** (سجل 11.1.1: python locking pending uv/Poetry) — لا lockfile بايثون |
| Version Constraints | **منفذة** — كل اعتمادية بنطاق >=,< صريح (9 بنود) |
| Dependency Auditing | جزئي — pip list يدوي؛ أداة تدقيق معلقة بالقرار |
| Security Monitoring | معلق — فجوة CI "dependency security" المسجلة |
| Development Dependencies Separation | **منفذة** — [project.optional-dependencies].dev الثلاثية |
| Production Dependencies Separation | منفذة — dependencies التشغيلية منفصلة عن dev |

### 2) تقييم الأدوات الأربعة (§7.2)

| Tool | Strength | Evaluation | ملاحظة القائم |
|---|---|---|---|
| pip | Standard Python Installer | Simple | الفعلي الحالي — pip install ".[dev]" بCI وMakefile |
| Poetry | Dependency and Project Management | Candidate | مرشح للإغلاق الشامل |
| uv | Fast Python Package and Environment Management | Candidate | مرشح — يتقاطع مع قرار المدير (ADR-1361) |
| pip-tools | Requirements Compilation | Candidate | مرشح للقفل التدريجي |

**"يجب إجراء مقارنة قبل الاختيار"** وفق المعايير السبعة حرفياً: Windows Compatibility · Python Compatibility · Lockfile Support · Team Workflow · CI Compatibility · Maintenance · Reproducibility — الخطة: [compatibility-audit-plan.md](compatibility-audit-plan.md) — القرار: ADR-1363 (Pending) — والسلف: ADR-1105-python-dependency-manager.md (المرحلة 11) وREP-007 (الإدارة عبر pyproject.toml — تعليق الملف الحرفي).

### 3) فئات الاعتماديات العشر (§7.3) مقابل القائم

| Category | §7.3 | الوضع الفعلي (pyproject) |
|---|---|---|
| Core Framework | Django | Django>=5.1,<5.3 |
| API Framework | Django REST Framework | djangorestframework>=3.15,<3.17 |
| Database Driver | PostgreSQL Driver | psycopg[binary]>=3.2,<4 |
| Validation | Pydantic or Django Validation | Django Validators (لا Pydantic — بلا حاجة) |
| Testing | pytest | pytest>=8.3,<9 + pytest-django>=4.9,<5 |
| Code Quality | Ruff | ruff>=0.8,<1 (dev) |
| Type Checking | mypy | **غير مثبت** — فجوة مسجلة |
| API Documentation | OpenAPI Integration | العقد المشترك api-v1.yaml (بلا مولد) |
| Background Jobs | Celery | celery[redis]>=5.4,<6 |
| Cache / Broker | Redis Client | redis>=5.0,<7 + python-dotenv>=1.0,<2 |

**"لا تتم إضافة مكتبة لمجرد أنها شائعة؛ يجب أن يكون لها استخدام واضح"** (§7.3 حرفياً) — القائمة القائمة (6 تشغيلية + 3 تطوير) تتجمد كما هي (§25).

### 4) حوكمة §7.4 السبع

اعتماد المطلوب فقط · مراجعة التراخيص والتوافق · فحص الثغرات · سياسة إصدارات واضحة (النطاقات) · مراجعة القديم · منع غير الموثوقة ("عدم استخدام حزم غير موثوقة" — عرف المستودع) · توثيق سبب المكتبات المهمة (تعليق pyproject العربي لكل بند — منفذ فعلاً).

## الاعتماديات

[python-runtime-specification.md](python-runtime-specification.md) · pyproject.toml · ADR-1105 · REP-007 · قراري ADR-1363/1361.

## معايير القبول

AC-05 (إدارة الاعتماديات مقيَّمة) — الأدوات الأربعة والمعايير السبعة والفئات العشر بجرد فعلي.

## المراجع

- [compatibility-audit-plan.md](compatibility-audit-plan.md) — BE-019 · [backend-environment-architecture.md](backend-environment-architecture.md) — BE-001.
