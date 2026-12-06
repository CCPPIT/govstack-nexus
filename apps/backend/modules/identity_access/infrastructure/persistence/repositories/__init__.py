"""
نقطة تصدير مستودعات مجال الهوية.
"""

from .django_user_repository import DjangoUserRepository  # تصدير المستودع

__all__ = ("DjangoUserRepository",)  # الإفصاح عن الرموز العامة
