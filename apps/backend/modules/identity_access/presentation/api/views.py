"""
============================================================================
واجهات REST لمجال الهوية والوصول — طبقة العرض
المسؤولية: HTTP فقط. تترجم الطلبات إلى أوامر/استعلامات وترجع المغلف القياسي
قاعدة معمارية: لا منطق أعمال هنا — المنطق في المجال والتنسيق في التطبيق
============================================================================
"""

from dataclasses import asdict  # استيراد تحويل dataclass إلى قاموس JSON-آمن

from rest_framework import status  # استيراد ثوابت رموز الحالة
from rest_framework.permissions import AllowAny  # استيراد إذن الوصول العام للتسجيل
from rest_framework.views import APIView  # استيراد أساس الواجهات القائم على الصنف

from shared.api.responses import success_response  # استيراد بناء الاستجابة الناجحة الموحدة

from ...application.commands.register_user import (  # استيراد أمر التسجيل ومعالجه
    RegisterUserCommand,
    RegisterUserHandler,
)
from ...domain.services.password_policy import PasswordPolicy  # استيراد سياسة كلمات المرور
from ...infrastructure.external_services.django_password_hasher import (
    DjangoPasswordHasher,  # استيراد تنفيذ التلبيد
)
from ...infrastructure.persistence.repositories.django_user_repository import (
    DjangoUserRepository,  # استيراد تنفيذ المستودع
)
from .serializers import RegisterUserSerializer  # استيراد مُسلسِل التسجيل


class RegisterUserView(APIView):  # واجهة نقطة تسجيل المستخدم
    """POST api/v1/identity/users/register — نقطة عامة واحدة للتسجيل في هذه المرحلة."""

    permission_classes = [AllowAny]  # التسجيل استثناء معلن للجميع (الأذون الافتراضية للمشروع: مصادقة إلزامية)

    def post(self, request):  # معالج طلب POST
        """تسجيل مستخدم جديد عبر حالة الاستخدام الرسمية وإرجاع المغلف القياسي."""
        serializer = RegisterUserSerializer(data=request.data)  # تهيئة المُسلسِل بمدخلات الطلب
        serializer.is_valid(raise_exception=True)  # التحقق الهيكلي — أخطاء الحقول تُغلَّف بالمعالج الموحد

        data = serializer.validated_data  # الحصول على المدخلات الصحيحة الهيكلياً
        command = RegisterUserCommand(  # بناء أمر حالة الاستخدام
            email=data["email"],  # البريد المعيَّر من المُسلسِل
            first_name=data["first_name"],  # الاسم الأول
            last_name=data["last_name"],  # اللقب
            password=data["password"],  # كلمة المرور الخام (تلبّد داخل المعالج فوراً)
        )  # نهاية بناء الأمر

        handler = RegisterUserHandler(  # تجميع المعالج بتنفيذاته (Composition Root مبسّط)
            user_repository=DjangoUserRepository(),  # تنفيذ المستودع فوق ORM
            password_hasher=DjangoPasswordHasher(),  # تنفيذ التلبيد فوق Django
            password_policy=PasswordPolicy(),  # سياسة كلمات المرور الافتراضية
        )  # نهاية التجميع

        dto = handler.handle(command)  # تنفيذ حالة الاستخدام — أخطاء المجال تترجم تلقائياً بالمعالج الموحد
        return success_response(  # الاستجابة بالمغلف القياسي
            data=asdict(dto),  # حمولة البيانات: قاموس DTO
            message="تم تسجيل المستخدم بنجاح",  # رسالة عربية للمستخدم
            status=status.HTTP_201_CREATED,  # حالة الإنشاء الناجح 201
        )  # نهاية الاستجابة
