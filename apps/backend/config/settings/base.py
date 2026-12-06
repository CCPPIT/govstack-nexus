"""
============================================================================
الإعدادات الأساسية المشتركة (Base Settings) — GOVSTACK NEXUS Backend
يورثها كل ملف بيئة (development / testing / production) ويخصص فوقها
القرار REP-012: إعدادات قائمة على البيئة — لا أسرار داخل الكود مطلقاً
============================================================================
"""

import os  # استيراد وحدة نظام التشغيل لقراءة متغيرات البيئة
from pathlib import Path  # استيراد فئة المسارات الحديثة للتعامل مع الملفات عبر الأنظمة

from django.utils.translation import gettext_lazy as _  # استيراد دالة الترجمة الكسولة لوصف اللغات
from dotenv import load_dotenv  # استيراد أداة تحميل ملفات البيئة إلى متغيرات النظام

BASE_DIR = Path(__file__).resolve().parent.parent.parent  # جذر تطبيق الـ Backend (apps/backend) حيث توجد config وmodules وmanage.py

REPO_ROOT = BASE_DIR.parent.parent  # جذر المستودع الكامل (govstack-nexus) حيث يوجد ملف .env المحلي


load_dotenv(REPO_ROOT / ".env", override=False)  # تحميل ملف .env من جذر المستودع إن وُجد دون تجاوز المتغيرات المضبوطة سلفاً

SECRET_KEY_DEFAULT = "dev-only-placeholder-key-NOT-FOR-PRODUCTION"  # قيمة مؤقتة للتطوير فقط (الإنتاج لا يملك افتراضات)
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", SECRET_KEY_DEFAULT)  # مفتاح Django: من البيئة دائماً

DEBUG = False  # وضع التصحيح معطل في الأساس؛ تفعله بيئة التطوير فقط (مبدأ الأمان افتراضياً)

ALLOWED_HOSTS: list[str] = []  # المضيفات المسموحة تُعرَّف في كل بيئة (الأساس فارغ بأمان)

INSTALLED_APPS = [  # قائمة التطبيقات المفعّلة: مدمجة Django + مجالات الأعمال المحلية
    "django.contrib.admin",  # لوحة الإدارة المدمجة
    "django.contrib.auth",  # نظام المصادقة المدمج (يُستبدل تدريجياً بمجال identity_access)
    "django.contrib.contenttypes",  # تتبع أنواع النماذج (أساس العلاقات العامة)
    "django.contrib.sessions",  # جلسات المستخدمين
    "django.contrib.messages",  # رسائل الإطار (تستخدمها لوحة الإدارة)
    "django.contrib.staticfiles",  # خدمة الملفات الساكنة
    "rest_framework",  # إطار Django REST لبناء واجهات الـ API
    "modules.identity_access",  # مجال الهوية والوصول: أول مجال يُنفَّذ كقالب DDD مرجعي
]

MIDDLEWARE = [  # سلسلة الطبقات الوسيطة لكل طلب HTTP بالترتيب الرسمي
    "django.middleware.security.SecurityMiddleware",  # طبقة الأمان الأساسية (رؤوس وتهيئة جلسات آمنة)
    "shared.presentation.middleware.CorrelationIdMiddleware",  # معرف الطلب الموحد للسجلات والتتبع (MVB-PH10.5 — BE-009)
    "django.contrib.sessions.middleware.SessionMiddleware",  # إدارة الجلسات
    "django.middleware.common.CommonMiddleware",  # خدمات مشتركة (التعامل مع الطلبات الشائعة)
    "django.middleware.csrf.CsrfViewMiddleware",  # الحماية من هجمات CSRF
    "django.contrib.auth.middleware.AuthenticationMiddleware",  # ربط الطلب بالمستخدم المصادَق
    "django.contrib.messages.middleware.MessageMiddleware",  # إدارة رسائل الإطار
    "django.middleware.clickjacking.XFrameOptionsMiddleware",  # الحماية من Clickjacking
]

ROOT_URLCONF = "config.urls"  # وحدة التوجيه الجذرية للمشروع

TEMPLATES = [  # إعدادات محرك القوالب (تستخدمه لوحة الإدارة أساساً)
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",  # محرك قوالب Django الرسمي
        "DIRS": [],  # مجلدات قوالب مخصصة إضافية (فارغة حالياً)
        "APP_DIRS": True,  # البحث عن القوالب داخل مجلدات التطبيقات تلقائياً
        "OPTIONS": {  # خيارات المحرك المتقدمة
            "context_processors": [  # معالجات السياق المتاحة للقوالب
                "django.template.context_processors.request",  # وصول القوالب لكائن الطلب
                "django.contrib.auth.context_processors.auth",  # وصول القوالب لمعلومات المستخدم
                "django.contrib.messages.context_processors.messages",  # وصول القوالب للرسائل
            ],  # نهاية معالجات السياق
        },  # نهاية الخيارات
    },  # نهاية تعريف المحرك
]  # نهاية قائمة المحركات

WSGI_APPLICATION = "config.wsgi.application"  # نقطة تطبيق WSGI المستخدمة في النشر المتزامن

MIGRATION_MODULES = {  # إعادة توجيه مجلد الترحيلات لكل تطبيق وفق البنية المستهدفة لـ DDD
    "identity_access": "modules.identity_access.infrastructure.persistence.migrations",  # ترحيلات المجال داخل طبقة البنية التحتية
}  # نهاية إعادة التوجيه
ASGI_APPLICATION = "config.asgi.application"  # نقطة تطبيق ASGI المستخدمة للنشر غير المتزامن مستقبلاً

AUTH_PASSWORD_VALIDATORS = [  # مدققات قوة كلمة المرور الرسمية في Django
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},  # منع التشابه مع بيانات المستخدم
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},  # فرض حد أدنى للطول
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},  # منع كلمات المرور الشائعة المسربة
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},  # منع كلمات المرور الرقمية الخالصة
]

LANGUAGE_CODE = "en"  # لغة لوحة الإدارة الداخلية (واجهات المستخدم النهائية تُعرَّب عبر Frontend)

LANGUAGES = [  # اللغات المدعومة رسمياً في المنصة (القرار التقني: عربي + إنجليزي)
    ("ar", _("Arabic")),  # اللغة العربية (RTL)
    ("en", _("English")),  # اللغة الإنجليزية (LTR)
]

TIME_ZONE = "UTC"  # التوقيت الموحد العالمي للخادم (تُحوَّل للتوقيت المحلي عند العرض)

USE_I18N = True  # تفعيل أنظمة التعريب المدمجة

USE_TZ = True  # تخزين التواريخ بتوقيت UTC مع وعي كامل بالمناطق الزمنية

STATIC_URL = "static/"  # بادئة عناوين الملفات الساكنة

STATIC_ROOT = BASE_DIR / "staticfiles"  # مجلد جمع الملفات الساكنة للنشر الإنتاجي

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"  # نوع المفتاح الأساسي التلقائي الحديث (64-بت)

REST_FRAMEWORK = {  # إعدادات إطار Django REST الموحدة للمشروع
    "DEFAULT_PERMISSION_CLASSES": [  # الأذونات الافتراضية لكل نقطة نهاية (مبدأ الإغلاق الافتراضي)
        "rest_framework.permissions.IsAuthenticated",  # رفض مجهولين افتراضياً؛ النقاط العامة تعلن AllowAny صراحة
    ],  # نهاية الأذونات الافتراضية
    "DEFAULT_AUTHENTICATION_CLASSES": [  # مصادِقات الطلبات المفعّلة افتراضياً
        "rest_framework.authentication.SessionAuthentication",  # مصادقة الجلسات (لوحة الإدارة + Frontend نفس الأصل)
    ],  # نهاية المصادِقات (يضاف JWT في مرحلة المصادقة الفعلية)
    "DEFAULT_PAGINATION_CLASS": "shared.api.responses.NexusPagination",  # موزّع الصفحات الموحد من الطبقة المشتركة
    "PAGE_SIZE": 20,  # حجم الصفحة الافتراضي في نتائج القوائم
    "EXCEPTION_HANDLER": "shared.api.exception_handler.nexus_exception_handler",  # معالج الاستثناءات الموحد: يفك شجرة الاستثناءات المشتركة إلى المغلف القياسي
    "DEFAULT_RENDERER_CLASSES": [  # المُخرِجات المسموحة
        "rest_framework.renderers.JSONRenderer",  # JSON فقط: الـ API لا يقدم صفحات مستعرض
    ],  # نهاية المخرجات
}

CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/1")  # عنوان وسيط طوابير Celery (Redis قاعدة 1)

CELERY_RESULT_BACKEND = os.environ.get("REDIS_URL", "redis://localhost:6379/0")  # عنوان تخزين نتائج المهام (Redis قاعدة 0)

CELERY_TASK_ALWAYS_EAGER = False  # تنفيذ المهام فعلياً عبر الوسيط (يفرضه Testing على الذاكرة)

LOGGING = {  # إعدادات السجلات الموحدة — منظمة بمعرف الطلب (MVB-PH10.5 — BE-009 / DOC-09)
    "version": 1,  # إصدار مخطط إعدادات السجلات
    "disable_existing_loggers": False,  # عدم تعطيل المسجلات المعرَّفة سلفاً
    "filters": {  # فلاتر تخصيص السجلات
        "request_id": {"()": "shared.presentation.middleware.RequestIdFilter"},  # ضخ معرف الطلب في كل سجل
    },  # نهاية الفلاتر
    "formatters": {  # منسّقات الإخراج
        "structured": {  # منسق JSON سطري (أساس التجميع الآلي للسجلات)
            "format": '{"level":"%(levelname)s","logger":"%(name)s","message":"%(message)s","request_id":"%(request_id)s"}',  # الحقول الموحدة
        },  # نهاية المنسق
    },  # نهاية المنسّقات
    "handlers": {  # قائمة معالجات الإخراج
        "console": {  # معالج الطباعة على وحدة التحكم
            "class": "logging.StreamHandler",  # فئة المعالج الرسمية
            "filters": ["request_id"],  # توصيل فلتر المعرف
            "formatter": "structured",  # الإخراج المنظم الموحد
        },  # نهاية معالج وحدة التحكم
    },  # نهاية المعالجات
    "root": {  # المسجل الجذري العام
        "handlers": ["console"],  # إخراج كل السجلات إلى وحدة التحكم
        "level": "INFO",  # مستوى التفصيل الافتراضي
    },  # نهاية المسجل الجذري
}  # نهاية إعدادات السجلات
