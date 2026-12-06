"""
نقطة تصدير شجرة الاستثناءات الموحدة للنظام كله.
"""

from .base import (  # استيراد كل أصناف الاستثناءات
    ApplicationError,  # أخطاء طبقة التطبيق
    ConflictError,  # أخطاء التعارض
    DomainError,  # أخطاء قواعد المجال
    NexusError,  # جذر الشجرة
    NotFoundError,  # أخطاء عدم الوجود
    PermissionDeniedError,  # أخطاء الصلاحيات
    ValidationError,  # أخطاء التحقق
)

__all__ = (  # الإفصاح عن الرموز العامة
    "ApplicationError",  # تصدير أخطاء التطبيق
    "ConflictError",  # تصدير أخطاء التعارض
    "DomainError",  # تصدير أخطاء المجال
    "NotFoundError",  # تصدير عدم الوجود
    "NexusError",  # تصدير الجذر
    "PermissionDeniedError",  # تصدير منع الصلاحية
    "ValidationError",  # تصدير أخطاء التحقق
)
