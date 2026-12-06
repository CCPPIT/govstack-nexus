"""
============================================================================
نقطة دخول WSGI — GOVSTACK NEXUS Backend
المدخل المتزامن التقليدي المستخدم مع خوادم مثل gunicorn في الإنتاج
============================================================================
"""

import os  # استيراد وحدة نظام التشغيل لضبط وحدة الإعدادات

from django.core.wsgi import get_wsgi_application  # استيراد منشئ تطبيق WSGI الرسمي من Django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")  # تعيين الإعدادات الافتراضية قبل تهيئة Django

application = get_wsgi_application()  # إنشاء كائن تطبيق WSGI الجاهز للخدمة عبر خادم إنتاج متزامن
