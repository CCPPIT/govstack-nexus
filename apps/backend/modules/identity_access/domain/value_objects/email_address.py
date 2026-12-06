"""
============================================================================
كائن قيمة: عنوان البريد الإلكتروني (Email Address)
يتحقق من الصحة ويعيّر القيمة عند الإنشاء — لا يمكن وجود بريد غير صالح
============================================================================
"""

import re  # استيراد وحدة التعابير النظامية للتحقق من الصيغة
from dataclasses import dataclass  # استيراد مزخرف dataclass

from shared.domain.base import ValueObject  # استيراد أساس كائنات القيمة المشتركة
from shared.exceptions.base import DomainError  # استيراد جذر أخطاء المجال الموحدة

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]{2,}$")  # نمط تحقق عملي: نص@نطاق.امتداد(حرفان فأكثر)


class InvalidEmailAddressError(DomainError):  # خطأ مجال: بريد إلكتروني غير صالح
    """يُرفع عند محاولة إنشاء عنوان بريد لا يطابق النمط المعتمد."""

    code = "INVALID_EMAIL"  # رمز الخطأ الموحد
    http_status = 422  # بيانات غير قابلة للمعالجة
    default_message = "عنوان البريد الإلكتروني غير صالح"  # رسالة عربية للمستخدم


@dataclass(frozen=True, kw_only=True)  # كائن قيمة ثابت بعد الإنشاء
class EmailAddress(ValueObject):  # كائن قيمة البريد الإلكتروني
    """عنوان بريد مُحقَّق ومُعيَّر — يضمن عدم وجود بريد غير صالح في أي مكان بالنظام."""

    value: str  # القيمة النصية النهائية (مُعيَّرة وحُرِّفت إلى الأحرف الصغيرة)

    def __post_init__(self) -> None:  # التحقق والتعيير بعد إنشاء dataclass مباشرة
        candidate = str(self.value).strip().lower()  # تنظيف الفراغات وتحويل كل الأحرف للصيغة الصغيرة
        if not EMAIL_PATTERN.match(candidate):  # فحص مطابقة النمط المعتمد
            raise InvalidEmailAddressError(f"صيغة البريد غير صالحة: {self.value!r}")  # رفع خطأ مجال برسالة تفصيلية
        object.__setattr__(self, "value", candidate)  # تخزين القيمة المُعيَّرة داخل كائن ثابت (الطريقة الرسمية لـ frozen)

    @property  # إعلان خاصية محسوبة
    def domain(self) -> str:  # خاصية استخراج نطاق البريد (الجزء بعد @)
        return self.value.split("@", 1)[1]  # إرجاع النطاق بعد علامة @
