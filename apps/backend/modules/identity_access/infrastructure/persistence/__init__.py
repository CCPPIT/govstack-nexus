"""
طبقة التخزين (Persistence) لمجال الهوية: نماذج ORM والمستودعات.
"""

from .models import UserModel  # تصدير نموذج التخزين (للاستخدام الإداري)
from .repositories.django_user_repository import DjangoUserRepository  # تصدير المستودع الجاهز للحقن

__all__ = ("DjangoUserRepository", "UserModel")  # الإفصاح عن الرموز العامة
