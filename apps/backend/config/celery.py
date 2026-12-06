"""
============================================================================
تطبيق Celery المركزي — GOVSTACK NEXUS Backend
يُستخدم للمهام الخلفية والجدولة الدورية (القرار التقني: Celery + Redis)
============================================================================
"""

import os  # استيراد وحدة نظام التشغيل لضبط متغير البيئة قبل تحميل Django

from celery import Celery  # استيراد الصنف الرئيسي لإنشاء تطبيق Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")  # تعيين الإعدادات الافتراضية قبل أي استيراد لـ Django

app = Celery("govstack_nexus")  # إنشاء تطبيق Celery باسم المشروع الرسمي

app.config_from_object("django.conf:settings", namespace="CELERY")  # تحميل إعدادات Celery من إعدادات Django ببادئة CELERY_

app.autodiscover_tasks()  # الاكتشاف التلقائي للمهام من وحدات مجال الأعمال (تتبع نمط tasks.py أو workers/tasks)
