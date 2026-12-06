#!/usr/bin/env python
"""
============================================================================
نقطة الدخول الإدارية (Management Entry Point) — GOVSTACK NEXUS Backend
ملف Django القياسي لتشغيل أوامر الإدارة: runserver / migrate / test ...
============================================================================
"""

import os  # استيراد وحدة نظام التشغيل لقراءة متغيرات البيئة
import sys  # استيراد وحدة النظام للوصول إلى مسار البحث عن الوحدات


def main() -> None:  # الدالة الرئيسية لتشغيل أوامر الإدارة
    """نقطة الدخول الرئيسية: تهيئة البيئة ثم تفويض Django لأداء الأمر المطلوب."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")  # الإعدادات الافتراضية: بيئة التطوير (قابلة للتجاوز)
    try:  # محاولة استيراد دالة تنفيذ الأوامر من Django
        from django.core.management import (
            execute_from_command_line,  # استيراد منفذ الأوامر الإدارية الرسمي
        )
    except ImportError as exc:  # التقاط خطأ عدم توفر Django
        raise ImportError(  # رفع خطأ واضح يشرح سبب المشكلة وحلها
            "تعذر استيراد Django. تأكد من تفعيل البيئة الافتراضية وتثبيت الاعتماديات: "  # نص الرسالة الجزء الأول
            'pip install -e ".[dev]" من مجلد apps/backend'  # نص الرسالة الجزء الثاني مع أمر الحل
        ) from exc  # ربط الخطأ الأصلي للتتبع الكامل
    execute_from_command_line(sys.argv)  # تنفيذ الأمر القادم من سطر الأوامر (runserver مثلاً)


if __name__ == "__main__":  # شرط التنفيذ المباشر للملف وليس استيراده
    main()  # استدعاء الدالة الرئيسية
