"""
============================================================================
شجرة الاستثناءات الموحدة — GOVSTACK NEXUS
كل استثناء يحمل: رمزاً منطقياً، رسالة عربية للمستخدم، وحالة HTTP مناسبة
يستهلكها معالج الاستثناءات الموحد في shared/api/exception_handler.py
============================================================================
"""


class NexusError(Exception):  # الجذر الأعلى لكل استثناءات المنصة
    """أساس كل الأخطاء: رمز منطقي موحد + رسالة عربية + حالة HTTP."""

    code: str = "NEXUS_ERROR"  # رمز الخطأ الافتراضي العام
    http_status: int = 500  # حالة HTTP الافتراضية: خطأ خادم داخلي
    default_message: str = "حدث خطأ غير متوقع في المنصة"  # رسالة عربية افتراضية عامة

    def __init__(self, message: str | None = None) -> None:  # الباني يقبل رسالة اختيارية
        self.user_message = message or self.default_message  # الرسالة المعطاة أو الافتراضية
        super().__init__(self.user_message)  # تمرير الرسالة للصنف الأب للسجلات والتتبع


class DomainError(NexusError):  # أخطاء انتهاك قواعد المجال (Business Rules)
    """خطأ في قواعد المجال: لا علاقة له بالـ HTTP لكن يُترجم إلى 400/409 غالباً."""

    code = "DOMAIN_ERROR"  # رمز افتراضي لأخطاء المجال
    http_status = 400  # طلب غير صالح منطقياً
    default_message = "انتهاك قاعدة في منطق الأعمال"  # رسالة افتراضية


class ApplicationError(NexusError):  # أخطاء طبقة التطبيق (حالات استخدام)
    """خطأ في حالة استخدام: كيان غير موجود، تعارض حالة، إلخ."""

    code = "APPLICATION_ERROR"  # رمز افتراضي لأخطاء التطبيق
    http_status = 400  # طلب غير قابل للمعالجة
    default_message = "تعذر تنفيذ العملية المطلوبة"  # رسالة افتراضية


class NotFoundError(ApplicationError):  # الخطأ: الكيان المطلوب غير موجود
    """الكيان المطلوب غير موجود في المستودع."""

    code = "NOT_FOUND"  # رمز الخطأ الموحد
    http_status = 404  # غير موجود
    default_message = "العنصر المطلوب غير موجود"  # رسالة افتراضية


class PermissionDeniedError(ApplicationError):  # الخطأ: منع الوصول
    """المستخدم لا يملك صلاحية تنفيذ هذه العملية."""

    code = "PERMISSION_DENIED"  # رمز الخطأ الموحد
    http_status = 403  # ممنوع
    default_message = "ليس لديك صلاحية تنفيذ هذه العملية"  # رسالة افتراضية


class ConflictError(ApplicationError):  # الخطأ: تعارض مع حالة قائمة
    """تعارض مع حالة قائمة (مثل بريد إلكتروني مستخدم مسبقاً)."""

    code = "CONFLICT"  # رمز الخطأ الموحد
    http_status = 409  # تعارض
    default_message = "العملية تتعارض مع حالة قائمة"  # رسالة افتراضية


class ValidationError(NexusError):  # الخطأ: بيانات مدخلة غير صالحة
    """فشل التحقق من صحة البيانات المدخلة."""

    code = "VALIDATION_ERROR"  # رمز الخطأ الموحد
    http_status = 422  # كيان غير قابل للمعالجة
    default_message = "البيانات المدخلة غير صالحة"  # رسالة افتراضية

    def __init__(self, message: str | None = None, details: list[str] | None = None) -> None:  # الباني يقبل تفاصيل الأخطاء
        self.details = details or []  # قائمة تفاصيل أخطاء التحقق (اختيارية)
        super().__init__(message)  # تفويض بناء الرسالة للجذر
