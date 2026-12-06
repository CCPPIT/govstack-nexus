"""
نقطة تصدير أساسات البنية التحتية المشتركة.
"""

from .base import DjangoRepository  # تصدير العقد العام للمستودعات

__all__ = ("DjangoRepository",)  # الإفصاح عن الرموز العامة
