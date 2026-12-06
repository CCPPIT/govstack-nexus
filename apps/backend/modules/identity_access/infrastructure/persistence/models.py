"""
============================================================================
نماذج ORM لمجال الهوية والوصول — طبقة البنية التحتية
سجلات التخزين الفيزيائية منفصلة تماماً عن كيانات المجال
قاعدة معمارية: النموذج هنا لا يُستورد من طبقة المجال إلا للأنواع المشتركة الزمنية
============================================================================
"""

import uuid  # استيراد وحدة المعرّفات الشاملة

from django.db import models  # استيراد أدوات نماذج Django

from shared.domain.base import (
    utc_now,  # استيراد دالة الزمن الموحدة من الأساس المشترك (سلوك وليس منطق مجال)
)


class UserModel(models.Model):  # سجل تخزين المستخدم في قاعدة البيانات
    """التمثيل الفيزيائي للمستخدم — تُترجمه مستودعات البنية التحتية من/إلى كيان المجال."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)  # المعرّف الشامل: مفتاح أساسي يولّد تلقائياً
    email = models.EmailField(max_length=255, unique=True, db_index=True)  # البريد: فريد ومفهرس للبحث السريع (تطابق مع كائن القيمة EmailAddress)
    first_name = models.CharField(max_length=100)  # الاسم الأول (حد الكائن FullName المعتمد)
    last_name = models.CharField(max_length=100)  # اللقب (حد الكائن FullName المعتمد)
    password_hash = models.CharField(max_length=255)  # بصمة كلمة المرور فقط — لا كلمات مرور خام في القاعدة أبداً
    status = models.CharField(  # حالة الحساب كنص تعداد
        max_length=32,  # حد نصي كافٍ لقيم التعداد
        choices=[  # خيارات الحالة المعتمدة (نسخة فيزيائية لتعداد المجال)
            ("pending_activation", "بانتظار التفعيل"),  # خيار الانتظار
            ("active", "مفعّل"),  # خيار المفعّل
            ("suspended", "موقوف"),  # خيار الإيقاف
            ("deactivated", "معطل"),  # خيار التعطيل
        ],  # نهاية الخيارات
        default="pending_activation",  # الحالة الافتراضية عند الإنشاء
    )  # نهاية تعريف حقل الحالة
    created_at = models.DateTimeField(default=utc_now, editable=False)  # زمن الإنشاء من دالة الزمن الموحدة (مُحفوظ دائماً بتوقيت UTC)
    updated_at = models.DateTimeField(null=True, blank=True)  # زمن آخر تعديل (فارغ قبل أي تعديل)

    class Meta:  # البيانات الوصفية للنموذج
        db_table = "identity_access_users"  # اسم الجدول الفيزيائي الموحد لاصطلاح اسم_المجال_الكيان
        verbose_name = "مستخدم (سجل مجال الهوية)"  # الاسم المفرد المعروض في الإدارة
        verbose_name_plural = "المستخدمون (سجلات مجال الهوية)"  # الاسم الجمعي المعروض
        ordering = ["-created_at"]  # الترتيب الافتراضي: الأحدث أولاً

    def __str__(self) -> str:  # تمثيل السجل نصياً للسجلات ولوحة الإدارة
        return f"{self.email} ({self.status})"  # عرض البريد والحالة معاً
