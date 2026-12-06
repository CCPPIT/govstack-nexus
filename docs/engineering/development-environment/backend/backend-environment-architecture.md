# معمارية بيئة تطوير الـBackend — Backend Environment Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيئة تطوير الـBackend (BE-001 — الوثيقة الأم للمرحلة 11.1.4) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تصميم بيئة تطوير Backend احترافية حرفياً "بشكل Modular · Maintainable · Secure · Testable · Scalable · Reproducible · API-First · Domain-Oriented" — **"وأن تدعم البيئة بناء نظام حكومي عالمي دون ربط منطق الأعمال بتفاصيل Django أو PostgreSQL"** (§2 حرفياً). هذه المرحلة تصميم-وثائقية بجرد فعلي — لا بناء ولا تثبيت.

## النطاق

نطاق §3 التسعة عشر (Python Runtime Architecture · Python Version Management · Virtual Environment Architecture · Python Dependency Management · Django Development Environment · DRF Environment · Backend Project Structure · DDD and Clean Architecture Compatibility · Configuration Management · Environment Variables · API Development Environment · Database Connectivity · Background Processing Assessment · Logging and Observability · Backend Testing Environment · Code Quality Tools · Security Architecture · Developer Workflow · Backend Readiness Validation) — وقيود §25 الستة عشر حصرية (Python Installation: NOT AUTHORIZED · Dependency Installation: NOT AUTHORIZED · Configuration Changes: NOT AUTHORIZED).

## التفاصيل التقنية

### 1) الصفات الثمانية مقابل الجسد الفعلي

| الصفة | الدليل الفعلي (جرد 2026-12-04) |
|---|---|
| Modular | Modular Monolith: **16 وحدة مجال** بmodules/ (identity_access مطبَّقة + 15 معلنة) + shared kernel + workers منفصلة |
| Maintainable | pyproject.toml مركزي (القرار REP-007) + تعليق عربي إلزامي لكل سطر + Ruff line-length=160 |
| Secure | production.py (SECURE_SSL_REDIRECT · HSTS سنة · كوكي آمنة · nosniff) + CSRF Middleware + إغلاق افتراضي DRF (IsAuthenticated) |
| Testable | pytest 22 اختباراً حياً (tests/unit + tests/architecture) + testing.py (:memory: · MD5 · EAGER) |
| Scalable | طبقات DDD مستقلة + workers/tasks قابلة للتوسعة + PostgreSQL 16 |
| Reproducible | pyproject قيود نطاقات (Django>=5.1,<5.3 · DRF>=3.15,<3.17) + CI pip install ".[dev]" + venv موثق |
| API-First | عقد packages/api-contracts/openapi/api-v1.yaml + /api/v1/ بprefix الإصدار + NexusPagination الموحد |
| Domain-Oriented | identity_access بطبقاتها الكاملة (domain/application/infrastructure/presentation) + فاحص الطبقات exit 0 |

### 2) المكدس المقترح ذو السبعة عشر (§4) مقابل القائم

| الطبقة | التقنية المقترحة | الوضع الفعلي |
|---|---|---|
| Language | Python | قائم — requires-python ">=3.12" + بيئة تحقق 3.13.18 |
| Framework | Django | قائم — Django>=5.1,<5.3 (LTS 5.2) |
| API | Django REST Framework | قائم — DRF>=3.15,<3.17 |
| Database | PostgreSQL | قائم — postgres:16-alpine (compose) + psycopg[binary]>=3.2,<4 |
| ORM | Django ORM | قائم — models.py بطبقة persistence حصراً |
| Dependency Management | uv / Poetry / pip | **Pending Evaluation (§1: PENDING DECISION)** — القائم: pip بقيود pyproject + REP-007 |
| Virtual Environment | venv | **Proposed** — القائم: setup-dev.ps1 (python -m venv .venv + Activate.ps1) + .gitignore |
| API Documentation | OpenAPI | قائم — api-v1.yaml (عقد المشتركة) |
| Testing | pytest / Django Test Framework | قائم — pytest>=8.3,<9 + pytest-django>=4.9,<5 |
| Linting | Ruff | قائم — ruff>=0.8,<1 (check + format) |
| Formatting | Ruff Formatter | قائم — [tool.ruff.format] (اقتباس مزدوج · مسافات) |
| Type Checking | mypy / Pyright | **غير مثبت** — فجوة مسجلة (سجل 11.1.1) |
| HTTP Testing | Bruno / Postman | مرشح — غير محسوم |
| Background Jobs | Celery | قائم كإعلان — celery[redis]>=5.4,<6 + config/celery.py + workers/ |
| Message Broker | Redis | قائم كإعلان — redis>=5.0,<7 + redis:7-alpine (compose) |
| Logging | Python Logging | قائم — LOGGING مركزي بمعرف الطلب (JSON منظَّم) |

**"هذه التقنيات مقترحة. يجب التحقق من توافق الإصدارات واختيار الأدوات قبل اعتمادها"** (§4 حرفياً) — الحسم ببوابة §26 وقرارات ADR-1360..1379.

### 3) خريطة الوثائق

BE-002 التشغيل · BE-003 البيئة الافتراضية · BE-004 الاعتماديات · BE-005 Django · BE-006 DRF · BE-007 الهيكل · BE-008 DDD · BE-009 التكوين · BE-010 الأسرار · BE-011 القاعدة · BE-012 المهام الخلفية · BE-013 السجلات · BE-014 الاختبار · BE-015 الجودة · BE-016 الأمن · BE-017 سير العمل · BE-018 سجل القرارات · BE-019 خطة تدقيق التوافق · BE-020 الجاهزية.

### 4) خطوط الحالة

Status: PROPOSED — PENDING APPROVAL (بوابة §26) · Implementation NOT STARTED · Repository Inspection: **منجز** (أدلة هذا الجرد) · **Python Installation: NOT AUTHORIZED** · **Dependency Installation: NOT AUTHORIZED** · **Configuration Changes: NOT AUTHORIZED**.

## الاعتماديات

المرحلة 11 (backend-environment-specification.md — المواصفة الأم) · 11.1 (DEA) · 11.1.1 (DERS) · 11.1.2 (WSA) · 11.1.3 (بيئة الواجهة — التكامل) · ADR-1103/1105/1107 (المرحلة 11).

## معايير القبول

AC-01 (النطاق معرف) — هذا الملف + §3 التسعة عشر موثقة · AC-19 (القرارات مسجلة) — BE-018 · AC-20 (المراجعة والاعتماد) — بوابة §26 (BE-020).

## المراجع

- [backend-environment-specification.md](../backend-environment-specification.md) — المواصفة الأم (المرحلة 11).
- [python-runtime-specification.md](python-runtime-specification.md) — BE-002 · [backend-readiness-report.md](backend-readiness-report.md) — BE-020.
- [adr-register.md](adr-register.md) — BE-018 · [repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-35/D-48.
