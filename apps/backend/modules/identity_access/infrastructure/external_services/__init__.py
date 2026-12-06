"""
خدمات خارجية لمجال الهوية: تنفيذات العقود فوق أدوات خارجية (Django hashers...).
"""

from .django_password_hasher import DjangoPasswordHasher  # تصدير المُلبي الجاهز للحقن

__all__ = ("DjangoPasswordHasher",)  # الإفصاح عن الرموز العامة
