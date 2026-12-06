"""
نقطة تصدير مهام الخلفية — تكتشفها Celery تلقائياً عبر autodiscover.
"""

from .health_tasks import ping  # تصدير مهمة فحص الصحة

__all__ = ("ping",)  # الإفصاح عن الرموز العامة
