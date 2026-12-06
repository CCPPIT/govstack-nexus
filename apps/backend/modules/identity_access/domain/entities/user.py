"""
============================================================================
كيان المجال: المستخدم (User) — جذر تجمعة الهوية
كل قواعد دورة حياة الحساب هنا فقط: التسجيل والتفعيل والإيقاف والتعطيل
============================================================================
"""

from dataclasses import dataclass  # استيراد مزخرف dataclass

from shared.domain.base import AggregateRoot  # استيراد أساس جذر التجمعة المشترك

from ..enums.user_status import UserStatus  # استيراد تعداد حالة المستخدم
from ..events.user_events import (  # استيراد أحداث المجال المعتمدة
    UserActivatedEvent,
    UserRegisteredEvent,
)
from ..value_objects.email_address import EmailAddress  # استيراد كائن قيمة البريد
from ..value_objects.full_name import FullName  # استيراد كائن قيمة الاسم
from .user_errors import InvalidUserStateError  # استيراد خطأ حالة المستخدم غير الصالحة


@dataclass(kw_only=True)  # كيان بمجموعة حقول مسماة إلزامية
class User(AggregateRoot):  # جذر تجمعة المستخدم
    """جذر تجمعة المستخدم: كل تعديل على الحالة يمر عبر دوال هذا الكيان فقط."""

    email: EmailAddress  # كائن قيمة البريد الإلكتروني المُحقَّق
    full_name: FullName  # كائن قيمة الاسم الكامل المُحقَّق
    password_hash: str  # بصمة كلمة المرور (لا تُخزَّن كلمة المرور الخام أبداً)
    status: UserStatus = UserStatus.PENDING_ACTIVATION  # الحالة الافتراضية عند التسجيل: بانتظار التفعيل

    @classmethod  # تعريف دالة مصنع على الصنف
    def register(  # دالة مصنع التسجيل: نقطة الإنشاء الوحيدة لمستخدم جديد
        cls,  # الصنف المستدعى
        *,  # إلزامية الوسائط المسماة
        email: EmailAddress,  # بريد المستخدم المُحقَّق
        full_name: FullName,  # اسمه الكامل المُحقَّق
        password_hash: str,  # بصمة كلمة مروره (تلبّدت في طبقة التطبيق عبر عقد المجال)
    ) -> "User":  # نوع الإرجاع: كيان مستخدم جديد
        """إنشاء مستخدم جديد بحالة انتظار التفعيل وتسجيل حدث التسجيل."""
        user = cls(email=email, full_name=full_name, password_hash=password_hash)  # بناء الكيان بالقيم المُحقَّقة
        user.register_event(  # تسجيل حدث مجال داخل التجمعة
            UserRegisteredEvent(aggregate_id=user.id, email=user.email.value)  # حدث التسجيل: معرّف الجمعية + بريده
        )  # نهاية تسجيل الحدث
        return user  # إرجاع المستخدم الجديد

    def activate(self) -> None:  # عملية تفعيل الحساب
        """تفعيل حساب منتظر؛ يمنع تفعيل حساب مفعّل أو موقوف أو معطل."""
        if self.status is not UserStatus.PENDING_ACTIVATION:  # التحقق أن الحالة تسمح بالتفعيل (قاعدة مجال)
            raise InvalidUserStateError(  # رفع خطأ انتهاك قاعدة دورة الحياة
                f"لا يمكن تفعيل حساب حالته: {self.status.value}"  # رسالة تفصيلية بالحالة الحالية
            )  # نهاية رفع الخطأ
        self.status = UserStatus.ACTIVE  # تغيير الحالة إلى مفعّل
        self.touch()  # تحديث ختم آخر تعديل
        self.register_event(  # تسجيل حدث التفعيل
            UserActivatedEvent(aggregate_id=self.id, email=self.email.value)  # حدث التفعيل: المعرّف + البريد
        )  # نهاية تسجيل الحدث

    def suspend(self) -> None:  # عملية الإيقاف الإداري المؤقت
        """إيقاف حساب مفعّل مؤقتاً بقرار حوكمة أو دعم."""
        if self.status is not UserStatus.ACTIVE:  # الإيقاف مسموح فقط لحساب مفعّل
            raise InvalidUserStateError(  # رفع خطأ قاعدة دورة الحياة
                f"لا يمكن إيقاف حساب حالته: {self.status.value}"  # رسالة تفصيلية
            )  # نهاية الخطأ
        self.status = UserStatus.SUSPENDED  # تغيير الحالة إلى موقوف
        self.touch()  # تحديث ختم التعديل

    def deactivate(self) -> None:  # عملية التعطيل النهائي
        """تعطيل نهائي للحساب (لا يُسمح بالعودة من هذه الحالة في هذه المرحلة)."""
        if self.status is UserStatus.DEACTIVATED:  # منع تعطيل حساب معطل أصلًا (idempotency بالرفض الصريح)
            raise InvalidUserStateError("الحساب معطل مسبقاً")  # رفع خطأ قاعدة دورة الحياة
        self.status = UserStatus.DEACTIVATED  # تغيير الحالة إلى معطل
        self.touch()  # تحديث ختم التعديل
