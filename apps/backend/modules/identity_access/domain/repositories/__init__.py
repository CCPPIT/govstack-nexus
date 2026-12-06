"""
نقطة تصدير عقود المستودعات لمجال الهوية والوصول.
"""

from .user_repository import UserRepository  # استيراد عقد مستودع المستخدمين

__all__ = ("UserRepository",)  # الإفصاح عن الرموز العامة
