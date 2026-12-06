"""
نقطة تصدير أحداث مجال الهوية والوصول.
"""

from .user_events import UserActivatedEvent, UserRegisteredEvent  # استيراد الحدثين المعتمدين

__all__ = ("UserActivatedEvent", "UserRegisteredEvent")  # الإفصاح عن الرموز العامة
