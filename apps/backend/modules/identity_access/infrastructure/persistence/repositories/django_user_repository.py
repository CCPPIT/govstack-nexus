"""
============================================================================
تنفيذ مستودع المستخدمين فوق Django ORM — طبقة البنية التحتية
ينفذ واجهة المجال UserRepository (Dependency Inversion): المجال لا يعرف ORM
============================================================================
"""

from uuid import UUID  # استيراد نوع المعرف الشامل

from shared.infrastructure.base import DjangoRepository  # استيراد أساس المستودعات المشترك

from ....domain.entities.user import User  # استيراد كيان المجال
from ....domain.enums.user_status import UserStatus  # استيراد تعداد الحالة
from ....domain.repositories.user_repository import UserRepository  # استيراد العقد المطلوب تنفيذه
from ....domain.repositories.user_repository_errors import (
    UserNotFoundError,  # استيراد خطأ عدم الوجود
)
from ....domain.value_objects.email_address import EmailAddress  # استيراد كائن قيمة البريد
from ....domain.value_objects.full_name import FullName  # استيراد كائن قيمة الاسم
from ..models import UserModel  # استيراد نموذج ORM الخاص بالمجال


class DjangoUserRepository(UserRepository, DjangoRepository[User]):  # مستودع Django ينفذ عقد المجال
    """التنفيذ الرسمي لمستودع المستخدمين فوق PostgreSQL/SQLite عبر ORM."""

    def add(self, user: User) -> None:  # حفظ مستخدم جديد
        """إنشاء السجل الفيزيائي المطابق لكيان المجال."""
        UserModel.objects.create(  # إنشاء سجل عبر ORM
            id=user.id,  # الحفاظ على معرّف الكيان المولّد في المجال
            email=user.email.value,  # البريد المعيَّر
            first_name=user.full_name.first_name,  # الاسم الأول
            last_name=user.full_name.last_name,  # اللقب
            password_hash=user.password_hash,  # البصمة فقط
            status=user.status.value,  # الحالة كنص تعداد
            created_at=user.created_at,  # الحفاظ على زمن إنشاء الكيان
            updated_at=user.updated_at,  # (فارغ غالباً عند الإنشاء الأول)
        )  # نهاية الإنشاء

    def get_by_id(self, user_id: UUID) -> User:  # جلب بمعرف
        """إرجاع كيان المستخدم أو رفع UserNotFoundError."""
        record = UserModel.objects.filter(pk=user_id).first()  # بحث بالمعرف مع إرجاع None عند الغياب
        if record is None:  # عدم وجود السجل
            raise UserNotFoundError()  # رفع خطأ المجال الموحد
        return self.to_entity(record)  # التحويل إلى كيان مجال وإرجاعه

    def get_by_email(self, email: EmailAddress) -> User:  # جلب بالبريد
        """إرجاع كيان المستخدم المطابق للبريد المعيَّر."""
        record = UserModel.objects.filter(email__iexact=email.value).first()  # بحث غير حساس للحالة (تعيير احتياطي)
        if record is None:  # عدم وجود السجل
            raise UserNotFoundError()  # رفع خطأ عدم الوجود
        return self.to_entity(record)  # التحويل وإرجاع الكيان

    def exists_by_email(self, email: EmailAddress) -> bool:  # فحص تفرد البريد
        """التحقق السريع من حجز البريد دون جلب الكيان كاملاً."""
        return UserModel.objects.filter(email__iexact=email.value).exists()  # استعلام وجود خفيف

    def to_entity(self, record: UserModel) -> User:  # تحويل سجل إلى كيان
        """بناء كيان مجال نقي من الحقول الفيزيائية."""
        return User(  # بناء الكيان
            id=record.id,  # نسخ المعرّف
            email=EmailAddress(value=record.email),  # إعادة بناء كائن القيمة (يتحقق مرة أخرى كإجراء دفاعي)
            full_name=FullName(first_name=record.first_name, last_name=record.last_name),  # إعادة بناء كائن الاسم
            password_hash=record.password_hash,  # نسخ البصمة
            status=UserStatus(record.status),  # إعادة بناء التعداد من النص
            created_at=record.created_at,  # نسخ زمن الإنشاء
            updated_at=record.updated_at,  # نسخ زمن التعديل
        )  # نهاية البناء

    def to_record(self, entity: User) -> UserModel:  # تحويل كيان إلى سجل
        """بناء كائن ORM غير محفوظ من الكيان (للاستخدام في عمليات التحديث المستقبلية)."""
        return UserModel(  # بناء السجل
            id=entity.id,  # نسخ المعرّف
            email=entity.email.value,  # نسخ البريد
            first_name=entity.full_name.first_name,  # نسخ الاسم الأول
            last_name=entity.full_name.last_name,  # نسخ اللقب
            password_hash=entity.password_hash,  # نسخ البصمة
            status=entity.status.value,  # نسخ الحالة
            created_at=entity.created_at,  # نسخ زمن الإنشاء
            updated_at=entity.updated_at,  # نسخ زمن التعديل
        )  # نهاية البناء
