"""
نقطة تصدير أساسات نمذجة المجال المشتركة (DDD Primitives).
"""

from .base import AggregateRoot, DomainEvent, Entity, ValueObject, utc_now  # تصدير الأساسات الخمسة

__all__ = (  # الإفصاح عن الرموز العامة
    "AggregateRoot",  # جذر التجمعة
    "DomainEvent",  # حدث المجال
    "Entity",  # الكيان
    "ValueObject",  # كائن القيمة
    "utc_now",  # دالة الزمن الموحدة
)
