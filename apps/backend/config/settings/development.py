"""
============================================================================
إعدادات بيئة التطوير (Development Settings) — GOVSTACK NEXUS Backend
مستوردة من base.py مع تفصيل مسموح للتصحيح والتطوير المحلي فقط
============================================================================
"""

from .base import *  # noqa: F403 — وراثة كاملة للإعدادات الأساسية المشتركة

DEBUG = True  # تفعيل وضع التصحيح: صفحات تفاصيل الأخطاء متاحة محلياً فقط

ALLOWED_HOSTS = ["localhost", "127.0.0.1", "0.0.0.0"]  # المضيفون المسموحون في التطوير المحلي فقط

DATABASES = {  # إعدادات قاعدة بيانات التطوير: PostgreSQL وفق البنية التقنية
    "default": {  # الاتصال الافتراضي
        "ENGINE": "django.db.backends.postgresql",  # مشغل PostgreSQL الحديث
        "NAME": os.environ.get("POSTGRES_DB", "govstack_nexus"),  # اسم القاعدة من البيئة بقيمة افتراضية للتطوير
        "USER": os.environ.get("POSTGRES_USER", "nexus_dev"),  # مستخدم القاعدة من البيئة
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "change-me-local-only"),  # كلمة المرور من البيئة (تطوير فقط)
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),  # عنوان الخادم من البيئة
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),  # منفذ الخادم من البيئة
    },  # نهاية الاتصال الافتراضي
}  # نهاية إعدادات القاعدة
