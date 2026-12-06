"""
كائنات القيمة لمجال الهوية والوصول.
"""

from .email_address import EmailAddress, InvalidEmailAddressError  # تصدير كائن قيمة البريد وخطأه
from .full_name import FullName  # تصدير كائن قيمة الاسم الكامل

__all__ = (  # الإفصاح عن الرموز العامة
    "EmailAddress",  # كائن قيمة البريد
    "FullName",  # كائن قيمة الاسم
    "InvalidEmailAddressError",  # خطأ بريد غير صالح
)
