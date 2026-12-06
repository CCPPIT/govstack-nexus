"""
============================================================================
استعلام: جلب مستخدم بالمعرّف (Get User Query + Handler)
مسار قراءة نظيف: أمر استعلام صريح -> مستودع -> DTO
============================================================================
"""

from dataclasses import dataclass  # استيراد مزخرف dataclass
from uuid import UUID  # استيراد نوع المعرف الشامل

from ...domain.repositories.user_repository import UserRepository  # استيراد عقد المستودع
from ..dto.user_dto import UserDTO  # استيراد كائن نقل البيانات


@dataclass(frozen=True)  # استعلام ثابت
class GetUserQuery:  # استعلام جلب مستخدم
    """مدخلات الاستعلام: معرّف المستخدم المطلوب فقط."""

    user_id: UUID  # معرّف المستخدم المطلوب


class GetUserHandler:  # معالج الاستعلام
    """منسّق مسار القراءة: جلب عبر المستودع ثم التحويل إلى DTO."""

    def __init__(self, user_repository: UserRepository) -> None:  # حقن المستودع عبر الباني
        """تهيئة المعالج بمستودع المستخدمين."""
        self._user_repository = user_repository  # تخزين مرجع المستودع

    def handle(self, query: GetUserQuery) -> UserDTO:  # تنفيذ الاستعلام
        """جلب المستخدم بالمعرّف؛ المستودع يرفع UserNotFoundError عند الغياب."""
        user = self._user_repository.get_by_id(query.user_id)  # جلب الكيان من المستودع
        return UserDTO.from_entity(user)  # التحويل إلى DTO وإرجاعه
