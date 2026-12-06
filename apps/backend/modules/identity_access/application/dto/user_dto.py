"""
============================================================================
كائن نقل البيانات: UserDTO — طبقة التطبيق
عقد قراءة فقط يُسلَّم لطبقة العرض؛ لا يكشف كيانات المجال مباشرة
============================================================================
"""

from dataclasses import dataclass  # استيراد مزخرف dataclass
from datetime import datetime  # استيراد نوع التاريخ والوقت
from uuid import UUID  # استيراد نوع المعرف الشامل

from ...domain.entities.user import User  # استيراد كيان المستخدم للتحويل منه


@dataclass(frozen=True)  # DTO ثابت للقراءة فقط
class UserDTO:  # كائن نقل بيانات المستخدم
    """الشكل المعتمد لتمثيل المستخدم خارج طبقة المجال (API/سجلات/أحداث)."""

    id: UUID  # معرّف المستخدم الشامل
    email: str  # البريد الإلكتروني كنص معيَّر
    first_name: str  # الاسم الأول
    last_name: str  # اللقب
    status: str  # حالة الحساب كنص (قيمة التعداد)
    created_at: datetime  # زمن إنشاء الحساب

    @classmethod  # دالة تحويل على الصنف
    def from_entity(cls, user: User) -> "UserDTO":  # بناء DTO من كيان المجال
        """التحويل الآمن من كيان المستخدم إلى كائن النقل."""
        return cls(  # بناء الكائن
            id=user.id,  # نسخ المعرّف
            email=user.email.value,  # نسخ قيمة البريد النصية
            first_name=user.full_name.first_name,  # نسخ الاسم الأول
            last_name=user.full_name.last_name,  # نسخ اللقب
            status=user.status.value,  # نسخ حالة الحساب كنص
            created_at=user.created_at,  # نسخ زمن الإنشاء
        )  # نهاية البناء
