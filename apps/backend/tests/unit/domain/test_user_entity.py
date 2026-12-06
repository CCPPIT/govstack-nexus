"""
============================================================================
اختبارات وحدة كيان المستخدم — قواعد دورة الحياة وكائنات القيمة
اختبارات نقية تماماً: لا قاعدة بيانات ولا Django ORM
============================================================================
"""

import pytest  # استيراد إطار الاختبار الرئيسي

from modules.identity_access.domain.entities.user import User  # استيراد الكيان تحت الاختبار
from modules.identity_access.domain.entities.user_errors import (
    InvalidUserStateError,  # استيراد خطأ الحالة غير الصالحة
)
from modules.identity_access.domain.services.password_policy import (
    PasswordPolicy,  # استيراد سياسة كلمات المرور
)
from modules.identity_access.domain.value_objects.email_address import (  # استيراد كائن البريد وخطأه
    EmailAddress,
    InvalidEmailAddressError,
)
from modules.identity_access.domain.value_objects.full_name import (  # استيراد كائن الاسم وخطأه
    FullName,
    InvalidFullNameError,
)


def make_user() -> User:  # دالة مساعدة لبناء مستخدم صالح للاختبارات
    """بناء مستخدم جديد بحالة افتراضية منتظرة التفعيل."""
    return User.register(  # إنشاء عبر دالة المصنع الرسمية
        email=EmailAddress(value="Test.User@Example.COM"),  # بريد بحروف مختلطة للتأكد من التعيير
        full_name=FullName(first_name="أحمد", last_name="الصالح"),  # اسم عربي كامل
        password_hash="hashed-password-placeholder",  # بصمة تجريبية
    )  # نهاية البناء


def test_email_value_object_normalizes_value() -> None:  # اختبار تعيير البريد
    """البريد يُحرَّف لحروف صغيرة ويُنظف من الفراغات عند الإنشاء."""
    email = EmailAddress(value="  Ali@NEXUS.example  ")  # إنشاء بمدخل غير نظيف
    assert email.value == "ali@nexus.example"  # التأكد من التعيير الكامل


def test_email_value_object_rejects_invalid() -> None:  # اختبار رفض البريد غير الصالح
    """البريد بلا نطاق صالح يرفع خطأ مجال محدداً."""
    with pytest.raises(InvalidEmailAddressError):  # توقع رفع الخطأ المتخصص
        EmailAddress(value="not-an-email")  # محاولة إنشاء بريد غير صالح


def test_full_name_rejects_empty_first_name() -> None:  # اختبار رفض الاسم الفارغ
    """الاسم الأول الفارغ يرفع خطأ مجال."""
    with pytest.raises(InvalidFullNameError):  # توقع رفع خطأ الاسم
        FullName(first_name="   ", last_name="الصالح")  # اسم أول فراغات فقط


def test_register_creates_pending_user_with_event() -> None:  # اختبار حالة التسجيل الافتراضية
    """المستخدم الجديد يبدأ بحالة انتظار التفعيل ويحمل حدث تسجيل متراكماً."""
    user = make_user()  # بناء المستخدم
    assert user.status.value == "pending_activation"  # التأكد من الحالة الابتدائية
    events = user.collect_events()  # سحب الأحداث المتراكمة
    assert len(events) == 1  # حدث تسجيل واحد فقط
    assert events[0].email == "test.user@example.com"  # الحدث يحمل البريد المعيَّر


def test_activate_from_pending_sets_active() -> None:  # اختبار التفعيل السليم
    """تفعيل حساب منتظر يعيّن الحالة مفعّلة ويسجل حدث التفعيل."""
    user = make_user()  # بناء المستخدم
    user.collect_events()  # تفريغ حدث التسجيل قبل التفعيل
    user.activate()  # تنفيذ التفعيل
    assert user.status.value == "active"  # التأكد من الحالة الجديدة
    assert len(user.collect_events()) == 1  # حدث تفعيل واحد متراكم


def test_activate_twice_raises() -> None:  # اختبار منع التفعيل المزدوج
    """تفعيل حساب مفعّل مسبقاً يرفع خطأ قاعدة دورة الحياة."""
    user = make_user()  # بناء المستخدم
    user.activate()  # تفعيل أول (سليم)
    with pytest.raises(InvalidUserStateError):  # توقع رفع الخطأ في المحاولة الثانية
        user.activate()  # تفعيل مكرر غير مسموح


def test_suspend_requires_active_status() -> None:  # اختبار قاعدة الإيقاف
    """إيقاف حساب لم يُفعّل بعد يرفع خطأ قاعدة دورة الحياة."""
    user = make_user()  # مستخدم منتظر التفعيل
    with pytest.raises(InvalidUserStateError):  # توقع الرفض
        user.suspend()  # إيقاف غير مسموح قبل التفعيل


def test_password_policy_returns_violations() -> None:  # اختبار سياسة كلمة المرور
    """كلمة مرور ضعيفة تعيد قائمة مخالفات عربية غير فارغة."""
    policy = PasswordPolicy()  # سياسة افتراضية
    violations = policy.validate("abc")  # كلمة مرور ضعيفة جداً
    assert len(violations) == 3  # ثلاث مخالفات: الطول والرقم والحرف الكبير
