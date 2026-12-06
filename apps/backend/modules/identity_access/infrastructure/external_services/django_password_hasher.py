"""
============================================================================
تنفيذ عقد تلبيد كلمات المرور فوق نظام Django — خدمة خارجية للبنية التحتية
ينفذ عقد المجال PasswordHasher: المجال لا يعرف شيئاً عن Django هنا
============================================================================
"""

from django.contrib.auth.hashers import (  # استيراد دوال التلبيد الرسمية من Django
    check_password,
    make_password,
)

from ...domain.services.password_hashing import PasswordHasher  # استيراد العقد المطلوب تنفيذه


class DjangoPasswordHasher(PasswordHasher):  # التنفيذ الرسمي فوق hashers Django
    """تلبيد وتمرير كلمات المرور باستخدام PBKDF2 الافتراضي في Django."""

    def hash(self, raw_password: str) -> str:  # تلبيد كلمة مرور خام
        """توليد بصمة آمنة غير قابلة للعكس."""
        return make_password(raw_password)  # تفويض التلبيد لنظام Django الموحد

    def verify(self, raw_password: str, password_hash: str) -> bool:  # التحقق من مطابقة
        """التحقق من أن الخام مطابق للبصمة المخزنة."""
        return check_password(raw_password, password_hash)  # تفويض التحقق لنظام Django
