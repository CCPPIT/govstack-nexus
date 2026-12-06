"""
============================================================================
جدول التوجيه الجذري (Root URLconf) — GOVSTACK NEXUS Backend
يحدد خريطة المسارات العليا: لوحة الإدارة + واجهات الـ API
============================================================================
"""

from django.contrib import admin  # استيراد وحدة لوحة الإدارة المدمجة في Django
from django.urls import include, path  # استيراد دوال التوجيه: تضمين مسارات فرعية وتعريف مسار

from shared.api.views import health_check  # استيراد نقطة فحص الصحة من الطبقة المشتركة

urlpatterns = [  # قائمة المسارات الجذرية الرسمية
    path("admin/", admin.site.urls),  # مسار لوحة إدارة Django (للتطوير والحوكمة الداخلية)
    path("api/v1/identity/", include("modules.identity_access.presentation.api.urls")),  # تضمين مسارات مجال الهوية والوصول تحت بادئة الإصدار الأول
    path("api/health/", health_check, name="health-check"),  # نقطة فحص الصحة العامة خارج الإصدارات (للمراقبة)
]  # نهاية قائمة المسارات
