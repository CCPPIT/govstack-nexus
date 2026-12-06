"""
============================================================================
حالة استخدام: تسجيل مستخدم جديد (Register User Command + Handler)
تُنسّق بين خدمات المجال وعقد المستودع — بلا أي منطق أعمال داخلها
============================================================================
"""

from dataclasses import dataclass  # استيراد مزخرف dataclass للأوامر

from shared.exceptions.base import (  # استيراد أخطاء التعارض والتحقق الموحدة
    ConflictError,
    ValidationError,
)

from ...domain.entities.user import User  # استيراد كيان المستخدم
from ...domain.repositories.user_repository import (
    UserRepository,  # استيراد عقد المستودع (الاعتمادية عبر الواجهة فقط)
)
from ...domain.services.password_hashing import PasswordHasher  # استيراد عقد التلبيد
from ...domain.services.password_policy import PasswordPolicy  # استيراد سياسة كلمات المرور
from ...domain.value_objects.email_address import EmailAddress  # استيراد كائن قيمة البريد
from ...domain.value_objects.full_name import FullName  # استيراد كائن قيمة الاسم
from ..dto.user_dto import UserDTO  # استيراد كائن نقل البيانات


@dataclass(frozen=True)  # أمر ثابت يمثل طلباً صريحاً
class RegisterUserCommand:  # أمر تسجيل مستخدم جديد
    """مدخلات حالة الاستخدام: كل ما يلزم لتسجيل مستخدم، ولا شيء غير ذلك."""

    email: str  # البريد الخام القادم من العرض (يتحقق منه المجال)
    first_name: str  # الاسم الأول الخام
    last_name: str  # اللقب الخام
    password: str  # كلمة المرور الخام (تلبّد فوراً ولا تُخزن)
    user_id: str | None = None  # معرّف اختياري (يولّد تلقائياً إن لم يمرَّر)


class RegisterUserHandler:  # معالج أمر التسجيل
    """منسّق حالة الاستخدام: تحقق -> بناء -> حفظ -> إرجاع DTO."""

    def __init__(  # حقن الاعتماديات عبر الباني (Dependency Injection)
        self,  # المثال الحالي
        user_repository: UserRepository,  # مستودع المستخدمين (واجهة مجال — أي تنفيذ يصلح)
        password_hasher: PasswordHasher,  # مُلبي كلمات المرور (عقد مجال)
        password_policy: PasswordPolicy,  # سياسة كلمات المرور (كائن قيمة)
    ) -> None:  # نهاية التوقيع
        """تهيئة المعالج بتعليق الاعتماديات المطلوبة."""
        self._user_repository = user_repository  # تخزين مرجع المستودع
        self._password_hasher = password_hasher  # تخزين مرجع المُلبي
        self._password_policy = password_policy  # تخزين مرجع السياسة

    def handle(self, command: RegisterUserCommand) -> UserDTO:  # تنفيذ حالة الاستخدام
        """تنفيذ التسجيل: سياسة كلمة المرور -> تحقق البريد -> فحص التفرد -> بناء -> حفظ."""
        violations = self._password_policy.validate(command.password)  # تقييم كلمة المرور وفق سياسة المجال
        if violations:  # وجود مخالفات يعني فشل التحقق
            raise ValidationError("كلمة المرور لا تستوفي السياسة المعتمدة", details=violations)  # رفع خطأ تحقق بالتفاصيل العربية

        email_vo = EmailAddress(value=command.email)  # بناء كائن قيمة البريد (يُحقق ويُعيّر أو يرفع خطأ مجال)
        name_vo = FullName(first_name=command.first_name, last_name=command.last_name)  # بناء كائن قيمة الاسم (يُحقق أو يرفع)

        if self._user_repository.exists_by_email(email_vo):  # فحص تفرد البريد قبل المحاولة
            raise ConflictError("البريد الإلكتروني مستخدم مسبقاً لحساب آخر")  # رفع خطأ تعارض واضح (409)

        password_hash = self._password_hasher.hash(command.password)  # تلبيد كلمة المرور عبر عقد المجال (التنفيذ: Django hasher)

        user = User.register(email=email_vo, full_name=name_vo, password_hash=password_hash)  # بناء الكيان عبر دالة المصنع (المعرّف يُولَّد داخلياً)

        self._user_repository.add(user)  # حفظ الكيان عبر المستودع (تنفيذ البنية التحتية)

        user.collect_events()  # سحب أحداث المجال المتراكمة (نشرها عبر Outbox في مرحلة لاحقة)

        return UserDTO.from_entity(user)  # إرجاع DTO للطبقة العرضية
