"""
============================================================================
وسيط معرف الطلب (Correlation ID Middleware) — GOVSTACK NEXUS Backend
يولد معرفاً فريداً لكل طلب (أو يلتقط الوارد المعقم) ويضمن ظهوره في
السجلات وبترويسة الاستجابة — أساس التتبع الموزع والمراقبة (BE-009 / BE-013)
============================================================================
"""

import logging  # وحدة السجلات القياسية
import re  # تعقيم الترويسة الواردة
import uuid  # توليد المعرفات الفريدة
from contextvars import ContextVar  # سياق آمن لكل طلب حتى مع التزامن

request_id_var: ContextVar[str] = ContextVar("request_id", default="-")  # حاوية السياق: معرف الطلب النشط

SAFE_REQUEST_ID = re.compile(r"^[A-Za-z0-9_.-]{8,64}$")  # نمط الترويسة المقبول: حروف أرقام ومحددات آمنة بطول محدود


class CorrelationIdMiddleware:  # الوسيط الرئيسي
    """يتيح معرف طلب موحداً عبر الطلب والاستجابة والسجلات."""

    def __init__(self, get_response):  # الباني يستقبل الدالة اللاحقة في السلسلة
        self.get_response = get_response  # تخزينها للنداء

    def __call__(self, request):  # نقطة النداء لكل طلب HTTP
        """ضبط المعرف وتنفيذ بقية السلسلة وإضافة الترويسة."""
        incoming = request.headers.get("X-Request-ID", "")  # الترويسة الواردة إن وجدت
        if SAFE_REQUEST_ID.match(incoming):  # واردة وسليمة الشكل
            request_id = incoming  # تبنّيها (تتبع منزلي عبر البوابات)
        else:  # غير واردة أو مشبوهة
            request_id = uuid.uuid4().hex[:16]  # توليد معرف محلي قصير فريد
        request.correlation_id = request_id  # إتاحة المعرف لكائن الطلب (للاستهلاك في views/سجلات)
        token = request_id_var.set(request_id)  # ربط السياق للفلتر والسجلات
        try:  # ضمان إعادة السياق حتى مع الاستثناءات
            response = self.get_response(request)  # تنفيذ بقية السلسلة
        finally:  # دائماً
            request_id_var.reset(token)  # تفريغ السياق
        response["X-Request-ID"] = request_id  # ترويسة الاستجابة للمستهلك والمراقبة
        return response  # إرجاع الاستجابة الموصوفة


class RequestIdFilter(logging.Filter):  # فلتر السجلات
    """يضخ معرف الطلب النشط في كل سجل يمر عبر المعالجات الموصولة به."""

    def filter(self, record: logging.LogRecord) -> bool:  # نقطة الفلترة
        """إضافة حقل request_id إلى السجل قبل التنسيق."""
        record.request_id = request_id_var.get("-")  # المعرف النشط أو "-" خارج سياق طلب
        return True  # السجل يمر دائماً (الفلتر للتخصيص لا للحجب)
