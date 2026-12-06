"""
============================================================================
اختبارات القياس التشغيلي — GOVSTACK NEXUS (BE-013 / BE-009)
فحص الصحة بالمغلف + فحص القاعدة الحي + معرف الطلب في الترويسات
============================================================================
"""

import re  # التحقق من نمط معرف الطلب

import pytest  # أدوات الاختبار
from django.test import Client  # عميل الاختبار الرسمي

REQUEST_ID_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{8,64}$")  # النمط الرسمي للمعرف (مطابق للوسيط)


@pytest.mark.django_db  # صلاحية الوصول لقاعدة الاختبار
def test_health_returns_standard_envelope() -> None:
    """نقطة الصحة تعيد المغلف القياسي مع فحص قاعدة حي ناجح."""
    response = Client().get("/api/health/")  # طلب فحص الصحة
    assert response.status_code == 200  # القاعدة متاحة في بيئة الاختبار
    payload = response.json()  # الجسم
    assert payload["success"] is True  # المغلف: نجاح
    assert payload["data"]["status"] == "ok"  # الحالة المنطقية
    assert payload["data"]["database"] == "ok"  # فحص SELECT 1 حي
    assert payload["data"]["version"] == "0.1.0"  # الإصدار الموثق


@pytest.mark.django_db  # صلاحية قاعدة الاختبار
def test_health_reveals_no_internal_details() -> None:
    """قاعدة الأمان: لا أسماء مضيفين ولا مسارات ولا تفاصيل بنية داخلية في الاستجابة."""
    body = str(Client().get("/api/health/").content)  # النص الخام للاستجابة
    for forbidden in ("sqlite", "password", "host", "localhost", ":memory:"):  # الأنماط المحظورة
        assert forbidden.lower() not in body.lower(), f"تسريب داخلي: {forbidden}"  # الرفض


@pytest.mark.django_db  # صلاحية قاعدة الاختبار
def test_correlation_id_generated_on_response() -> None:
    """كل استجابة تحمل X-Request-ID مولداً بالنمط الرسمي."""
    response = Client().get("/api/health/")  # طلب بلا ترويسة واردة
    header = response.headers.get("X-Request-ID", "")  # الترويسة الصادرة
    assert REQUEST_ID_PATTERN.match(header) is not None  # مولدة وسليمة الشكل


@pytest.mark.django_db  # صلاحية قاعدة الاختبار
def test_correlation_id_echoes_safe_incoming_header() -> None:
    """ترويسة واردة سليمة الشكل تُتبنى (تتبع منزلي) — والمشوهة تُستبدل بمولد آمن."""
    safe = "trace-12345678"  # معرف وارد سليم
    response = Client().get("/api/health/", headers={"X-Request-ID": safe})  # طلب بالمعرف
    assert response.headers.get("X-Request-ID") == safe  # تبنّي المعرف الوارد
    malicious = "x" * 80 + "<script>"  # معرف مشوه متعدي الطول والمحارف
    reshaped = Client().get("/api/health/", headers={"X-Request-ID": malicious})  # طلب بالمعرف المشوه
    assert REQUEST_ID_PATTERN.match(reshaped.headers.get("X-Request-ID", "")) is not None  # استبدال آمن
