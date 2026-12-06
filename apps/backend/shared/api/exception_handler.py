"""
============================================================================
معالج الاستثناءات الموحد — GOVSTACK NEXUS
يترجم شجرة الاستثناءات المشتركة (shared/exceptions) إلى المغلف القياسي
ويغلف أيضاً أخطاء DRF الافتراضية (التحقق والمصادقة) بنفس الشكل
============================================================================
"""

from rest_framework.response import Response  # استيراد صنف الاستجابة لتلميح النوع
from rest_framework.views import exception_handler as drf_exception_handler  # المعالج الافتراضي من DRF

from shared.exceptions.base import NexusError  # استيراد جذر شجرة الاستثناءات المشتركة

from .responses import error_response  # استيراد دالة بناء استجابة الفشل الموحدة


def nexus_exception_handler(exc, context) -> Response | None:  # معالج الاستثناءات البديل المسجل في إعدادات DRF
    """ترجمة أي استثناء معروف إلى المغلف القياسي، أو تسليمه لمعالج DRF."""
    if isinstance(exc, NexusError):  # الاستثناء من الشجرة المشتركة للمنصة
        return error_response(  # بناء استجابة فشل موحدة
            message=exc.user_message,  # الرسالة العربية الموجّهة للمستخدم
            code=exc.code,  # رمز الخطأ المنطقي الموحد
            status=exc.http_status,  # حالة HTTP المعرفة على صنف الاستثناء
            details=getattr(exc, "details", None),  # تفاصيل إضافية إن وُجدت (أخطاء التحقق مثلاً)
        )  # نهاية بناء الاستجابة

    response = drf_exception_handler(exc, context)  # تفويض باقي الأنواع للمعالج الافتراضي من DRF (404/403/تحقق...)

    if response is not None:  # نجح المعالج الافتراضي في تصنيف الاستثناء
        payload = response.data  # الحصول على جسم الخطأ الأصلي من DRF
        message = payload.get("detail", "فشل الطلب") if isinstance(payload, dict) else "فشل التحقق من المدخلات"  # رسالة مفهومة أو افتراضية
        code = getattr(exc, "default_code", "DRF_ERROR").upper()  # رمز خطأ DRF المميز بحروف كبيرة
        response.data = {  # استبدال الجسم بالمغلف القياسي دون تغيير حالة HTTP
            "success": False,  # فشل الطلب
            "data": None,  # لا بيانات عند الفشل
            "message": message,  # رسالة الخطأ المستخرجة
            "error": {"code": code, "message": message, "details": payload if not isinstance(payload, dict) or "detail" not in payload else None},  # تفاصيل
        }  # نهاية المغلف
    return response  # إرجاع الاستجابة المغلّفة أو None إن لم يُعالَج (Django سيتولاه)
