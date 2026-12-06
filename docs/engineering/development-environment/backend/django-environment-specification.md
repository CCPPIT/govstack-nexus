# مواصفة بيئة Django — Django Environment Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة Django (BE-005 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق بيئة تطوير Django (§8) — إطار الـBackend المقترح والقائم — دون إنشاء Project/Apps جديد (§25).

## النطاق

مسؤوليات §8.1 التسع + معمارية الإعدادات §8.2 + حدود التطبيقات §8.3 — بجرد فعلي كامل.

## التفاصيل التقنية

### 1) مسؤوليات Django التسع (§8.1) — الدليل الفعلي

| المسؤولية | الدليل |
|---|---|
| Application Configuration | apps.py بidentity_access + INSTALLED_APPS بbase.py |
| Request Lifecycle | MIDDLEWARE السلسلة الرسمية (base.py:40) |
| URL Routing | ROOT_URLCONF "config.urls" + /api/v1/identity/ + /api/health/ |
| Middleware | CsrfViewMiddleware + CorrelationIdMiddleware (shared) |
| Authentication Integration | SessionAuthentication افتراضياً (يضاف JWT بمرحلة المصادقة) |
| ORM Integration | Django ORM بطبقة persistence حصراً (models.py) |
| Management Commands | manage.py + DJANGO_SETTINGS_MODULE=config.settings.development |
| Admin Interface | presentation/admin.py بidentity_access |
| Security Middleware | CsrfViewMiddleware + SecurityMiddleware + تعزيزات production.py |

### 2) معمارية الإعدادات (§8.2) — **"هذه بنية مقترحة وليست ملفات منفذة"** (حرفياً) والفعلي منفذ منذ المراحل السابقة

| ملف §8.2 | القائم (config/settings/) | المحتوى المفتاحي |
|---|---|---|
| __init__.py | قائم | حزمة الإعدادات |
| base.py | قائم | المشترك: INSTALLED_APPS · MIDDLEWARE · REST_FRAMEWORK · CELERY_* · LOGGING |
| development.py | قائم | DEBUG=True · PostgreSQL محلياً (POSTGRES_* من البيئة) |
| testing.py | قائم | DEBUG=False · SQLite :memory: · MD5 hasher · CELERY_TASK_ALWAYS_EAGER=True |
| production.py | قائم | DEBUG=False · ALLOWED_HOSTS من البيئة · SSL/HSTS/كوكي آمنة |

المبادئ السبعة (§8.2) كلها مطبَّقة: Base مشتركة · Development محلية · Testing للاختبارات · Production منفصلة · لا Secrets بالملفات (os.environ.get بقيم افتراضية آمنة "change-me-local-only") · التحقق عند التشغيل (رفض غياب [مطلوب] بإنتاج) · منع Development بالإنتاج (DJANGO_SETTINGS_MODULE يتحكم).

### 3) حدود تطبيقات Django (§8.3) — **"هذه Bounded Contexts مرشحة للنقاش وليست جميعها ضمن MVP المعتمد"** (حرفياً)

القائمة المرشحة العشر (identity · organizations · providers · marketplace · building_blocks · service_design · compliance · interoperability · workflows · governance) مقابل الفعلي **الأغنى: 16 وحدة**:

| §8.3 المرشح | الفعلي (modules/) | الحالة |
|---|---|---|
| identity | identity_access | **مطبَّقة كاملة الطبقات** (44 ملفاً: domain/application/infrastructure/presentation) |
| organizations / providers / building_blocks / service_design / compliance / interoperability / workflows | نفس الأسماء قائمة | **معلنة** (placeholder — ملف واحد لكل منها) |
| marketplace | marketplace_catalog | معلنة (تسمية موسعة) |
| governance | audit_governance | معلنة (تسمية موسعة) |
| — (غير مرشحة §8.3) | block_composition · country_profiles · deployments · notifications · sandbox · software_products | **ستة إضافية** من مراحل 10.x — "مرشحة للنقاش" كما هي |

قرار هيكل الوحدات: ADR-1367 (Proposed) — حد السياقات: ADR-1368 (Pending).

## الاعتماديات

[drf-environment-specification.md](drf-environment-specification.md) · [backend-structure-specification.md](backend-structure-specification.md) · ADR-1364/1366 · [../backend-environment-specification.md](../backend-environment-specification.md).

## معايير القبول

AC-06 (معمارية Django موثقة) — التسع + §8.2 + §8.3 بجرد فعلي · AC-08 (الهيكل مراجع) — مقارنة المرشح/الفعلي.

## المراجع

- [ddd-compatibility-specification.md](ddd-compatibility-specification.md) — BE-008 · [configuration-specification.md](configuration-specification.md) — BE-009.
