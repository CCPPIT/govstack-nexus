"""
نقطة تصدير طبقة الـ API المشتركة: المغلف والاستجابات والنقاط العامة.
"""

from .responses import (  # تصدير أدوات الاستجابة الموحدة
    NexusPagination,
    error_response,
    success_response,
)

__all__ = (  # الإفصاح عن الرموز العامة
    "NexusPagination",  # موزّع الصفحات الموحد
    "error_response",  # دالة استجابة الفشل
    "success_response",  # دالة استجابة النجاح
)
