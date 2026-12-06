# النموذج المرجعي لوحدة مجال الأعمال (DDD Module Template)

> الوحدة المنفذة `modules/identity_access/` هي **التطبيق الحي** لهذا النموذج — انسخ منه عند بناء أي مجال جديد.

## الهيكل الرسمي للوحدة

```
module_name/
├── domain/                          # الطبقة الأعمق: قواعد الأعمال النقية
│   ├── entities/                    # الكيانات (لها هوية ودورة حياة)
│   ├── value_objects/               # كائنات القيمة (ثابتة، هويتها قيمها)
│   ├── aggregates/                  # جذور التجمعة (حدود الاتساق)
│   ├── repositories/                # عقود المستودعات (واجهات فقط!)
│   ├── services/                    # خدمات المجال (سياسات، عقود خارجية)
│   ├── events/                      # أحداث المجال (حقائق وقعت)
│   └── exceptions.py                # استثناءات المجال
├── application/                     # حالات الاستخدام والتنسيق
│   ├── commands/                    # أوامر تغيير الحالة + معالجاتها
│   ├── queries/                     # استعلامات القراءة + معالجاتها
│   ├── dto/                         # كائنات نقل البيانات للعرض
│   └── (لا منطق أعمال هنا إطلاقاً)
├── infrastructure/                  # تنفيذ العقود فوق أدوات حقيقية
│   ├── persistence/
│   │   ├── models.py                # نماذج ORM (منفصلة عن الكيانات!)
│   │   ├── repositories/            # مستودعات تنفذ عقود المجال
│   │   └── migrations/              # ترحيلات المجال الخاصة
│   ├── external_services/           # تنفيذات فوق خدمات خارجية (hashers...)
│   └── event_handlers/              # مستقبلاً: مستمعو أحداث مجالات أخرى
├── presentation/                    # واجهات HTTP
│   ├── api/
│   │   ├── serializers.py           # تحقق هيكلي فقط
│   │   ├── views.py                 # ترجمة HTTP → أوامر/استعلامات
│   │   ├── urls.py                  # مسارات المجال
│   │   └── permissions.py           # أذونات مخصصة
│   └── admin.py                     # تكامل لوحة الإدارة
└── apps.py                          # تعريف تطبيق Django
```

## مسؤوليات الطبقات

| الطبقة             | المسؤولية                          | يُسمح لها بالاعتماد على          |
| ------------------ | ---------------------------------- | ------------------------------- |
| **Domain**         | قواعد الأعمال والمنطق الجوهري      | الأساسات المشتركة `shared/` فقط |
| **Application**    | حالات الاستخدام والتنسيق           | Domain + عقود Infrastructure    |
| **Infrastructure** | قاعدة البيانات والتكاملات الخارجية | Domain (لتنفيذ عقوده)           |
| **Presentation**   | REST API وHTTP                     | Application فقط                 |

## القاعدة الصارمة رقم 1

> **يجب ألا تعتمد طبقة Domain على Django ORM أو تفاصيل HTTP أو مزودي قواعد البيانات.**

التحقق العملي: ملفات `domain/` لا تحتوي أي `import django` أو `from rest_framework`. هذا ما يجعل اختبارات الوحدة تعمل بأجزاء الثانية بلا قاعدة بيانات (انظر `apps/backend/tests/unit/domain/`).

## مثال التدفق الكامل: تسجيل مستخدم

```
POST /api/v1/identity/users/register
  → Presentation: RegisterUserSerializer (تحقق هيكلي)
  → Presentation: بناء RegisterUserCommand
  → Application: RegisterUserHandler
      → Domain: PasswordPolicy.validate()          [قاعدة أعمال]
      → Domain: EmailAddress + FullName (VOs)      [تحقق مجال]
      → Application: repository.exists_by_email()  [عبر العقد]
      → Domain: hasher.hash()                      [عقد مجال]
      → Domain: User.register()                    [مصنع يصدر حدثاً]
      → Application: repository.add(user)          [تنفيذ ORM]
  → Presentation: success_response(dto, 201)
```
