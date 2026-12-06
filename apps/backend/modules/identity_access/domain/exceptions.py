"""
============================================================================
استثناءات مجال الهوية والوصول — نقطة تصدير مجمّعة لكل أخطاء المجال
تُستهلك من طبقات التطبيق والعرض دون معرفة تفاصيل أماكن تعريفها
============================================================================
"""

from .entities.user_errors import InvalidUserStateError  # خطأ حالة المستخدم غير الصالحة
from .repositories.user_repository_errors import UserNotFoundError  # خطأ عدم وجود المستخدم
from .value_objects.email_address import InvalidEmailAddressError  # خطأ بريد غير صالح
from .value_objects.full_name import InvalidFullNameError  # خطأ اسم غير صالح

__all__ = (  # الإفصاح عن الرموز العامة للمجال
    "InvalidEmailAddressError",  # تصدير خطأ البريد
    "InvalidFullNameError",  # تصدير خطأ الاسم
    "InvalidUserStateError",  # تصدير خطأ الحالة
    "UserNotFoundError",  # تصدير عدم وجود المستخدم
)
