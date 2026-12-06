"""
============================================================================
كائن قيمة: الاسم الكامل (Full Name)
يضمن عدم وجود أسماء فارغة أو تجاوز حدود الطول المعتمدة
============================================================================
"""

from dataclasses import dataclass  # استيراد مزخرف dataclass

from shared.domain.base import ValueObject  # استيراد أساس كائنات القيمة المشتركة
from shared.exceptions.base import DomainError  # استيراد جذر أخطاء المجال

MAX_NAME_LENGTH = 100  # الحد الأقصى لطول الاسم الفردي المعتمد


class InvalidFullNameError(DomainError):  # خطأ مجال: اسم غير صالح
    """يُرفع عند اسم فارغ أو يتجاوز الحد الأقصى للطول."""

    code = "INVALID_FULL_NAME"  # رمز الخطأ الموحد
    http_status = 422  # بيانات غير قابلة للمعالجة
    default_message = "الاسم غير صالح: يجب ألا يكون فارغاً وألا يتجاوز 100 حرفاً"  # رسالة عربية


@dataclass(frozen=True, kw_only=True)  # كائن قيمة ثابت
class FullName(ValueObject):  # كائن قيمة الاسم الكامل
    """اسم كامل مُحقَّق من الاسم الأول واللقب مع تنظيف الفراغات."""

    first_name: str  # الاسم الأول
    last_name: str  # اللقب (اسم العائلة)

    def __post_init__(self) -> None:  # التحقق بعد الإنشاء مباشرة
        first = str(self.first_name).strip()  # تنظيف الاسم الأول من الفراغات
        last = str(self.last_name).strip()  # تنظيف اللقب من الفراغات
        if not first or not last:  # فحص عدم الفارغ في الجزأين
            raise InvalidFullNameError("يجب إدخال الاسم الأول واللقب")  # رفع خطأ المجال
        if len(first) > MAX_NAME_LENGTH or len(last) > MAX_NAME_LENGTH:  # فحص حدود الطول
            raise InvalidFullNameError(f"أي من الاسمين يتجاوز {MAX_NAME_LENGTH} حرفاً")  # رفع خطأ المجال
        object.__setattr__(self, "first_name", first)  # تخزين الاسم الأول المنظف
        object.__setattr__(self, "last_name", last)  # تخزين اللقب المنظف

    @property  # إعلان خاصية محسوبة
    def full(self) -> str:  # الخاصية التي تجمع الاسم الكامل بصيغة العرض
        return f"{self.first_name} {self.last_name}".strip()  # دمج الاسمين بمسافة واحدة
