"""
============================================================================
نقطة دخول ASGI — GOVSTACK NEXUS Backend
المدخل غير المتزامن (يدعم WebSockets مستقبلاً) وفق البنية المستهدفة
============================================================================
"""

import os  # استيراد وحدة نظام التشغيل لضبط وحدة الإعدادات

from django.core.asgi import get_asgi_application  # استيراد منشئ تطبيق ASGI الرسمي من Django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")  # تعيين الإعدادات الافتراضية قبل تهيئة Django

application = get_asgi_application()  # إنشاء كائن تطبيق ASGI الجاهز للخدمة عبر خادم غير متزامن (uvicorn/daphne)
