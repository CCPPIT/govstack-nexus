"""
============================================================================
تسجيل نماذج المجال في لوحة إدارة Django — طبقة العرض (الإدارة)
للحوكمة الداخلية أثناء التطوير؛ تُستبدل بوابة Admin المستقلة لاحقاً
============================================================================
"""

from django.contrib import admin  # استيراد وحدة الإدارة الرسمية

from ..infrastructure.persistence.models import UserModel  # استيراد نموذج التخزين


@admin.register(UserModel)  # تسجيل النموذج في لوحة الإدارة
class UserModelAdmin(admin.ModelAdmin):  # إعدادات عرض المستخدمين في الإدارة
    """تهيئة عرض سجلات المستخدمين: الأعمدة والبحث والتصفية."""

    list_display = ("email", "first_name", "last_name", "status", "created_at")  # أعمدة القائمة الرئيسية
    search_fields = ("email", "first_name", "last_name")  # حقول البحث المتاح للمشرفين
    list_filter = ("status",)  # مصفيات جانبية للحالة
    readonly_fields = ("id", "created_at", "updated_at")  # حقول للقراءة فقط في نموذج التحرير
    ordering = ("-created_at",)  # الترتيب الافتراضي: الأحدث أولاً
