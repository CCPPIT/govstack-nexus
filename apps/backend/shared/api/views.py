"""
============================================================================
نقاط النهاية المشتركة — GOVSTACK NEXUS
نقطة فحص الصحة العامة التي تستهلكها المراقبة والحاويات (healthcheck)
المبدأ (BE-013): فحص فعلي للاتصال بنتيجة منطقية — بلا أي تفاصيل داخلية حساسة
============================================================================
"""

from django.db import connection  # اتصال قاعدة البيانات الافتراضي للفحص
from rest_framework.decorators import (  # مزخرفات تعريف النقاط الوظيفية
    api_view,
    permission_classes,
)
from rest_framework.permissions import AllowAny  # إذن الوصول العام (فحص الصحة للمراقبة)

from .responses import error_response, success_response  # دوال المغلف القياسي

BACKEND_VERSION = "0.1.0"  # إصدار الـ Backend المتوافق مع pyproject.toml


def _database_status() -> str:  # فاحص القاعدة
    """تنفيذ استعلام حي بسيط وإرجاع حالة منطقية فقط — بلا تفاصيل الخطأ."""
    try:  # الفحص قد يفشل عند تعذر الاتصال
        with connection.cursor() as cursor:  # مؤشر الاتصال الافتراضي
            cursor.execute("SELECT 1")  # استعلام حي بأقل كلفة
        return "ok"  # الاتصال سليم
    except Exception:  # أي فشل اتصال
        return "unavailable"  # حالة منطقية موحدة بلا تفاصيل


@api_view(["GET"])  # النقطة تستقبل طلبات GET فقط
@permission_classes([AllowAny])  # فحص الصحة استثناء عام متاح دون مصادقة (لمراقبة الحاويات)
def health_check(request):  # تعريف نقطة فحص الصحة
    """الإبلاغ عن صحة الخدمة والقاعدة: 200 عند السلامة و503 عند تعذر القاعدة."""
    database = _database_status()  # الحالة الفعلية للاتصال
    if database == "ok":  # الخدمة والقاعدة سليمتان
        return success_response(  # الاستجابة بالمغلف القياسي
            data={"status": "ok", "service": "govstack-nexus-backend", "version": BACKEND_VERSION, "database": database},  # بيانات الحالة المنطقية حصراً
            message="الخدمة تعمل بنجاح",  # رسالة عربية للمستخدم
        )  # نهاية الاستجابة الناجحة
    return error_response(  # القاعدة متعذرة: فشل حرج
        message="الخدمة تعمل لكن قاعدة البيانات غير متاحة",  # رسالة آمنة بلا تفاصيل
        code="DATABASE_UNAVAILABLE",  # الرمز الموحد للتنبيه الآلي
        status=503,  # فشل حرج: orchestrator يصم الحاوية unhealthy
        details={"database": database},  # الحالة المنطقية فقط
    )  # نهاية الاستجابة الفاشلة
