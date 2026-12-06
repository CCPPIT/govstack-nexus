"""
============================================================================
إعدادات بيئة الإنتاج (Production Settings) — GOVSTACK NEXUS Backend
أصعب إعدادات: أي قيمة ناقصة تُوقف التشغيل فوراً بدلاً من التشغيل غير الآمن
============================================================================
"""

from .base import *  # noqa: F403 — وراثة كاملة للإعدادات الأساسية المشتركة

DEBUG = False  # وضع التصحيح معطل إلزامياً في الإنتاج

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]  # مفتاح Django إلزامي من البيئة: غيابه يوقف التشغيل فوراً (لا قيم افتراضية في الإنتاج)

ALLOWED_HOSTS = [  # المضيفون المسموحون في الإنتاج من متغير البيئة حصراً
    host.strip()  # تنظيف فراغات كل مضيف
    for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",")  # فصل القائمة بالفواصل من البيئة
    if host.strip()  # تجاهل القيم الفارغة
]  # نهاية بناء قائمة المضيفين

DATABASES = {  # إعدادات قاعدة بيانات الإنتاج: PostgreSQL من متغيرات البيئة حصراً
    "default": {  # الاتصال الافتراضي
        "ENGINE": "django.db.backends.postgresql",  # مشغل PostgreSQL
        "NAME": os.environ["POSTGRES_DB"],  # اسم القاعدة إلزامي من البيئة
        "USER": os.environ["POSTGRES_USER"],  # المستخدم إلزامي من البيئة
        "PASSWORD": os.environ["POSTGRES_PASSWORD"],  # كلمة المرور إلزامية من البيئة
        "HOST": os.environ["POSTGRES_HOST"],  # العنوان إلزامي من البيئة
        "PORT": os.environ["POSTGRES_PORT"],  # المنفذ إلزامي من البيئة
        "CONN_MAX_AGE": 60,  # إعادة استخدام الاتصالات لمدة دقيقة لتحسين الأداء
    },  # نهاية الاتصال
}  # نهاية الإعدادات

SECURE_SSL_REDIRECT = True  # إعادة توجيه كل الطلبات إلى HTTPS إلزامياً

SESSION_COOKIE_SECURE = True  # منع إرسال كوكي الجلسة إلا عبر HTTPS

CSRF_COOKIE_SECURE = True  # منع إرسال كوكي CSRF إلا عبر HTTPS

SECURE_HSTS_SECONDS = 31536000  # تفعيل HSTS لسنة كاملة (فرض HTTPS على المستعرض)

SECURE_HSTS_INCLUDE_SUBDOMAINS = True  # توسيع HSTS ليشمل النطاقات الفرعية

SECURE_CONTENT_TYPE_NOSNIFF = True  # منع تخمين أنواع المحتوى من المتصفح

X_FRAME_OPTIONS = "DENY"  # منع تضمين الموقع في إطارات أخرى (حماية من Clickjacking)

CELERY_TASK_ALWAYS_EAGER = False  # تنفيذ المهام فعلياً عبر الوسيط في الإنتاج
