"""
نقطة تصدير كيانات مجال الهوية والوصول.
"""

from .user import User  # استيراد كيان المستخدم (جذر التجمعة)
from .user_errors import InvalidUserStateError  # استيراد خطأ دورة الحياة

__all__ = ("InvalidUserStateError", "User")  # الإفصاح عن الرموز العامة
