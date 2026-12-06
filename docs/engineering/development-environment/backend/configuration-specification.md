# مواصفة التكوين — Configuration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة التكوين (BE-009 — §11) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق آلية إدارة Configuration الموحدة (§11) — بجرد فعلي — دون تعديل ملفات تكوين (§25: Configuration Changes NOT AUTHORIZED).

## النطاق

التصنيفات السبع + المتطلبات الستة — والربط بإعدادات Django القائمة و.env.example.

## التفاصيل التقنية

### 1) التصنيفات السبعة (§11) — الدليل الفعلي

| Configuration | المسؤولية | القائم |
|---|---|---|
| Application Settings | إعدادات التطبيق | base.py (LANGUAGE_CODE en · TIME_ZONE UTC · USE_TZ True) |
| Framework Configuration | إعداد Django | INSTALLED_APPS · MIDDLEWARE · ROOT_URLCONF |
| Database Settings | الاتصال | development.py (POSTGRES_* من البيئة) · testing.py (:memory:) |
| Security Settings | ضوابط الأمن | production.py (SSL · HSTS · كوكي) + CSRF |
| API Settings | إعداد الـAPI | REST_FRAMEWORK المركزي (base.py:101) |
| Logging Settings | السجلات | LOGGING المركزي (base.py:122) + LOG_LEVEL/LOG_FORMAT |
| Integration Settings | الخدمات الخارجية | مجموعات .env.example 6-8 (EXTERNAL · AI · STORAGE) |
| Worker Settings | المهام الخلفية | CELERY_BROKER_URL · CELERY_RESULT_BACKEND · CELERY_TASK_ALWAYS_EAGER |

### 2) المتطلبات الستة (§11) — حالة كل متطلب

1. Centralized Configuration → config/settings حصراً + .env.example موحد (الخرج ROOT-008) **منفذ** · 2. Environment-Specific Settings → الإعدادات ×5 **منفذة** · 3. Configuration Validation → رفض غياب [مطلوب] بالإنتاج + DJANGO_SETTINGS_MODULE واضح **منفذ** · 4. Secret Isolation → os.environ حصراً + قاعدة §12 **منفذة** · 5. Secure Defaults → قيم افتراضية آمنة ("change-me-local-only") + DEBUG=False بtesting/production **منفذة** · 6. Documented Configuration Keys → تعليق عربي لكل متغير ب.env.example **منفذة**.

### 3) نمط التبديل

DJANGO_SETTINGS_MODULE هو المفتاح: development (manage.py الافتراضي) → testing (pytest ini_options) → production (بيئات النشر) — دون تغيير كود.

## الاعتماديات

[secrets-management-policy.md](secrets-management-policy.md) · config/settings ×5 · .env.example · قراري ADR-1374/1378.

## معايير القبول

AC-10 (استراتيجية التكوين معرفة) — التصنيفات السبعة والمتطلبات الستة بجرد فعلي.

## المراجع

- [../backend-environment-specification.md](../backend-environment-specification.md) · [django-environment-specification.md](django-environment-specification.md) — BE-005.
