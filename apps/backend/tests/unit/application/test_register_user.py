"""
============================================================================
اختبارات وحدة حالة استخدام تسجيل المستخدم
بمستودع ذاكرة وملبي كلمات مرور وهمي — عزل كامل عن ORM وقاعدة البيانات
============================================================================
"""

import pytest  # استيراد إطار الاختبار

from modules.identity_access.application.commands.register_user import (  # استيراد الأمر ومعالجه
    RegisterUserCommand,
    RegisterUserHandler,
)
from modules.identity_access.domain.entities.user import (
    User,  # استيراد الكيان لتخزينه في المستودع الوهمي
)
from modules.identity_access.domain.repositories.user_repository import (
    UserRepository,  # استيراد العقد لتنفيذه
)
from modules.identity_access.domain.services.password_hashing import (
    PasswordHasher,  # استيراد عقد التلبيد لتنفيذه
)
from modules.identity_access.domain.services.password_policy import (
    PasswordPolicy,  # استيراد السياسة
)
from shared.exceptions.base import ConflictError, ValidationError  # استيراد الأخطاء المتوقعة


class InMemoryUserRepository(UserRepository):  # مستودع ذاكرة ينفذ عقد المجال
    """مستودع اختبار بسيط بقاموس داخل الذاكرة."""

    def __init__(self) -> None:  # تهيئة التخزين الفارغ
        self._users: dict[str, User] = {}  # خريطة بريد -> كيان

    def add(self, user: User) -> None:  # حفظ مستخدم
        self._users[user.email.value] = user  # تخزين بمفتاح البريد المعيَّر

    def get_by_id(self, user_id):  # جلب بمعرف (غير مستخدم في هذه الاختبارات)
        raise AssertionError("غير مستخدم في اختبارات التسجيل")  # فشل صريح إن استدعي خطأً

    def get_by_email(self, email):  # جلب بالبريد
        return self._users[email.value]  # إرجاع الكيان المخزن

    def exists_by_email(self, email) -> bool:  # فحص الوجود
        return email.value in self._users  # التحقق من المفتاح


class PlainPasswordHasher(PasswordHasher):  # مُلبي وهمي للاختبار
    """تلبيد وهمي سريع يثبت تمرير المسار دون حسابات حقيقية."""

    def hash(self, raw_password: str) -> str:  # تلبيد وهمي
        return f"plain::{raw_password}"  # بصمة نمطية واضحة

    def verify(self, raw_password: str, password_hash: str) -> bool:  # تحقق وهمي
        return password_hash == f"plain::{raw_password}"  # مقارنة مباشرة


def make_handler() -> tuple[RegisterUserHandler, InMemoryUserRepository]:  # مصنع تجهيز المعالج بمكونات وهمية
    """بناء معالج جاهز بمستودع ذاكرة ومُلبي وهمي."""
    repo = InMemoryUserRepository()  # مستودع الذاكرة
    handler = RegisterUserHandler(  # بناء المعالج
        user_repository=repo,  # حقن المستودع الوهمي
        password_hasher=PlainPasswordHasher(),  # حقن المُلبي الوهمي
        password_policy=PasswordPolicy(),  # سياسة افتراضية
    )  # نهاية البناء
    return handler, repo  # إرجاع المعالج والمستودع للفحص


def test_register_user_success_returns_dto() -> None:  # اختبار المسار السعيد
    """التسجيل السليم يعيد DTO مكتملاً بحالة انتظار التفعيل ويخزن المستخدم."""
    handler, repo = make_handler()  # تجهيز المعالج
    command = RegisterUserCommand(email="NEW.User@Nexus.example", first_name="سالم", last_name="الفهد", password="Passw0rd1")  # بناء الأمر
    dto = handler.handle(command)  # تنفيذ حالة الاستخدام
    assert dto.email == "new.user@nexus.example"  # البريد معيَّر في الناتج
    assert dto.status == "pending_activation"  # الحالة الابتدائية صحيحة
    stored = repo._users[dto.email]  # التحقق من التخزين الفعلي
    assert stored.password_hash.startswith("plain::")  # البصمة عبر المُلبي الوهمي


def test_register_rejects_weak_password() -> None:  # اختبار رفض كلمة المرور الضعيفة
    """كلمة مرور ضعيفة ترفع خطأ تحقق مع تفاصيل عربية."""
    handler, _ = make_handler()  # تجهيز المعالج
    with pytest.raises(ValidationError) as excinfo:  # توقع خطأ تحقق
        handler.handle(RegisterUserCommand(email="user@nexus.example", first_name="سالم", last_name="الفهد", password="abc"))  # كلمة مرور ضعيفة
    assert excinfo.value.details  # وجود تفاصيل المخالفات


def test_register_rejects_duplicate_email() -> None:  # اختبار رفض البريد المكرر
    """تسجيل نفس البريد مرتين يرفع خطأ تعارض (409)."""
    handler, _ = make_handler()  # تجهيز المعالج
    handler.handle(RegisterUserCommand(email="dup@nexus.example", first_name="سالم", last_name="الفهد", password="Passw0rd1"))  # تسجيل أول
    with pytest.raises(ConflictError):  # توقع تعارض في الثاني
        duplicate = RegisterUserCommand(email="DUP@nexus.example", first_name="سالم", last_name="الفهد", password="Passw0rd1")  # بريد مطابق بعد التعيير
        handler.handle(duplicate)  # توقع الرفض هنا
