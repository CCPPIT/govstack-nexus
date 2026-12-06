"""
============================================================================
مغلف الاستجابة القياسي وموزّع الصفحات الموحد — GOVSTACK NEXUS
كل نقاط النهاية تُرجع نفس الشكل: { success, data, message, error }
مطابق لعقد packages/api-contracts/openapi/api-v1.yaml
============================================================================
"""

from rest_framework.pagination import PageNumberPagination  # استيراد موزّع الصفحات الرسمي الأساسي
from rest_framework.response import Response  # استيراد صنف الاستجابة الموحد من DRF


def success_response(  # دالة بناء استجابة نجاح موحدة
    data=None,  # حمولة البيانات (أي نوع قابل للتسلسل JSON)
    message: str | None = None,  # رسالة عربية موجّهة للمستخدم (اختيارية)
    status: int = 200,  # حالة HTTP (200 الافتراضي، أو 201 عند الإنشاء)
) -> Response:  # نوع الإرجاع: استجابة DRF
    """بناء استجابة نجاح بالمغلف القياسي: success=True وبيانات في data."""
    return Response(  # بناء الاستجابة
        {"success": True, "data": data, "message": message},  # جسم المغلف القياسي الثلاثي
        status=status,  # تعيين حالة HTTP المطلوبة
    )  # نهاية بناء الاستجابة


def error_response(  # دالة بناء استجابة فشل موحدة
    message: str,  # رسالة عربية موجّهة للمستخدم
    code: str = "UNKNOWN_ERROR",  # رمز الخطأ المنطقي الموحد
    status: int = 400,  # حالة HTTP المناسبة للخطأ
    details=None,  # تفاصيل إضافية اختيارية (مثل قائمة أخطاء الحقول)
) -> Response:  # نوع الإرجاع: استجابة DRF
    """بناء استجابة فشل بالمغلف القياسي: success=False وخطأ مصنّف في error."""
    return Response(  # بناء الاستجابة
        {"success": False, "data": None, "message": message, "error": {"code": code, "message": message, "details": details}},  # جسم المغلف مع كائن الخطأ
        status=status,  # تعيين حالة HTTP للخطأ
    )  # نهاية بناء الاستجابة


class NexusPagination(PageNumberPagination):  # موزّع الصفحات الموحد لكل نقاط القوائم
    """موزّع صفحات يُخرج ضمن المغلف القياسي الموحد للمنصة."""

    page_size = 20  # حجم الصفحة الافتراضي
    page_size_query_param = "page_size"  # اسم معامل الاستعلام لضبط حجم الصفحة من العميل
    max_page_size = 100  # الحد الأقصى لحجم الصفحة لحماية الخادم

    def get_paginated_response(self, data) -> Response:  # تجاوز شكل استجابة التصفح للمغلف القياسي
        return Response(  # بناء الاستجابة
            {
                "success": True,  # التصفح جزء من استجابة ناجحة
                "data": data,  # عناصر الصفحة الحالية
                "message": None,  # لا رسالة في استجابات القوائم
                "pagination": {  # كتلة بيانات التصفح الوصفية
                    "page": self.page.number,  # رقم الصفحة الحالية
                    "page_size": self.get_page_size(self.request),  # حجم الصفحة الفعلي المستخدم
                    "total_items": self.page.paginator.count,  # إجمالي العناصر المطابقة
                    "total_pages": self.page.paginator.num_pages,  # إجمالي عدد الصفحات
                },  # نهاية كتلة التصفح
            },  # نهاية الجسم
        )  # نهاية بناء الاستجابة
