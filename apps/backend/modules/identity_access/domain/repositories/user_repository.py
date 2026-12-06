"""
============================================================================
عقد مستودع المستخدمين (User Repository Contract)
واجهة مجال نقية: طبقة التطبيق تعتمد عليها، وطبقة البنية التحتية تنفذها
قاعدة معمارية: المجال يعرّف العقد؛ التخزين يكمل التنفيذ (Dependency Inversion)
============================================================================
"""

from abc import ABC, abstractmethod  # استيراد أدوات الفئات المجردة لتعريف العقد
from uuid import UUID  # استيراد نوع المعرف الشامل

from ..entities.user import User  # استيراد كيان المستخدم
from ..value_objects.email_address import EmailAddress  # استيراد كائن قيمة البريد


class UserRepository(ABC):  # العقد المجرد لمستودع المستخدمين
    """العمليات المطلوبة من أي مستودع مستخدمين (ORM/ذاكرة/بعيد)."""

    @abstractmethod  # إعلان العملية الأولى إلزامية
    def add(self, user: User) -> None:  # إضافة مستخدم جديد إلى المستودع
        """حفظ مستخدم جديد (لم يُحفظ من قبل)."""
        ...  # التنفيذ في الطبقات الملموسة

    @abstractmethod  # إعلان العملية الثانية
    def get_by_id(self, user_id: UUID) -> User:  # جلب مستخدم بمعرفه
        """إرجاع المستخدم أو رفع UserNotFoundError عند غيابه."""
        ...  # التنفيذ في الطبقات الملموسة

    @abstractmethod  # إعلان العملية الثالثة
    def get_by_email(self, email: EmailAddress) -> User:  # جلب مستخدم ببريده
        """إرجاع المستخدم المطابق للبريد أو رفع UserNotFoundError."""
        ...  # التنفيذ في الطبقات الملموسة

    @abstractmethod  # إعلان العملية الرابعة
    def exists_by_email(self, email: EmailAddress) -> bool:  # فحص وجود بريد مسجل
        """إرجاع True إن كان البريد محجوزاً لمستخدم قائم."""
        ...  # التنفيذ في الطبقات الملموسة
