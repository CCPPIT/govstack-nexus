# مواصفة هيكل الـBackend — Backend Structure Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة هيكل الـBackend (BE-007 — §8.3 + §10.2) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق هيكل مشروع Backend (Modules Architecture) — بجرد فعلي — دون إنشاء Apps أو ملفات جديدة (§25).

## النطاق

جذر apps/backend + وحدات المجال + kernel المشترك + workers + الاختبارات — مقابَلاً ب§8.3 و§10.2.

## التفاصيل التقنية

### 1) الجذر الفعلي مقابل المقترح (§6.2)

| عنصر | القائم | الحالة |
|---|---|---|
| .venv/ | غائب (مستثنى بgitignore — بيئة التحقق خارج المستودع) | مقترح |
| config/ | قائم (celery.py · urls.py · wsgi/asgi + settings ×5) | قائم أغنى (celery.py إضافي) |
| modules/ | قائم — **16 وحدة** | قائم |
| shared/ | قائم — kernel بطبقاته (api · domain · infrastructure · presentation · utilities · exceptions) | قائم أغنى من المقترح |
| tests/ | قائم (unit + architecture) | قائم |
| manage.py · pyproject.toml | قائمان | قائمان |
| workers/ | قائم (tasks/health_tasks.py · schedules/ · monitoring/) | قائم إضافي |

### 2) الوحدات الست عشرة — مقارنة §8.3

المطبَّقة الكاملة: **identity_access** (44 ملفاً — الوحيدة المنفذة، فاعلية مثبتة بtests) · المعلنة (placeholder ملف واحد لكل منها): organizations · providers · building_blocks · service_design · compliance · interoperability · workflows · marketplace_catalog · audit_governance · block_composition · country_profiles · deployments · notifications · sandbox · software_products — **"هذه Bounded Contexts مرشحة للنقاش وليست جميعها ضمن MVP المعتمد"** (§8.3 حرفياً) — الإعلان لا يلزم التنفيذ المبكر.

### 3) هيكل الوحدة المقترح (§10.2) مقابل identity_access الفعلي

| §10.2 | identity_access الفعلي |
|---|---|
| domain/entities | domain/entities (user.py · user_errors.py) ✓ |
| domain/value_objects | domain/value_objects (email_address · full_name) ✓ |
| domain/aggregates | domain/aggregates ✓ |
| domain/repositories | domain/repositories (user_repository + أخطاؤه) ✓ |
| domain/services | domain/services (password_hashing · password_policy) ✓ |
| domain/events | domain/events (user_events) ✓ |
| domain/exceptions | domain/exceptions.py ✓ |
| application/commands | application/commands (register_user) ✓ |
| application/queries | application/queries (get_user) ✓ |
| application/dto | application/dto (user_dto) ✓ |
| application/interfaces — services | بالواجهات بdomain/repositories (المسار المكافئ) — التسمية بقرار ADR-1368 |
| infrastructure/persistence | infrastructure/persistence (models · repositories · migrations/0001) ✓ |
| infrastructure/external_services | infrastructure/external_services (django_password_hasher) ✓ |
| presentation/api · admin.py | presentation/api (serializers · views · urls · permissions) + admin.py + apps.py ✓ |
| tests/unit · integration · acceptance | بالجذر المركزي tests/ (وحدة + معمارية) — نمط المستودع |

الفجوات التسمية الوحيدة (aggregates فارغ · interfaces بالمسار المكافئ) تُحسم بقرار ADR-1367 — **"هذا هيكل مستهدف، وليس أمراً بإنشاء كل المجلدات الآن"** (عرف المراحل الموحدة).

## الاعتماديات

[django-environment-specification.md](django-environment-specification.md) · [ddd-compatibility-specification.md](ddd-compatibility-specification.md) · قراري ADR-1367/1368.

## معايير القبول

AC-08 (الهيكل مراجع) — الجذر + الوحدات الست عشرة + مقابلة §10.2 بالفعلي.

## المراجع

- [../target-directory-structure.md](../target-directory-structure.md) — الهيكل الأم (المرحلة 11).
