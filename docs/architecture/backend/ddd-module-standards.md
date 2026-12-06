# مواصفة معايير وحدات Domain (DDD Module Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معايير وحدات Domain Modules — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-04 |
| **الخرج المرتبط** | BE-004 — DDD Module Standards |
| **الإصدار / الحالة** | 1.0 — Proposed (مطابق للقالب المنفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

اعتماد قالب الوحدة القياسي بمسؤوليات كل طبقة، ومطابقته للوحدة المرجعية المنفذة (identity_access)، وتوثيق قرار علاقة Django Apps بالوحدات.

## النطاق

- **يشمل:** قالب الوحدة، مسؤوليات الطبقات الأربع، القيود، قرار الربط مع Django.
- **لا يشمل:** تنفيذ وحدات جديدة (تتبع قاعدة الإنشاء عند الاعتماد — DOC-02).

## التفاصيل التقنية

### 1) قالب الوحدة (§6) مطبقاً في identity_access

| المجلد | المحتوى | المرجع المنفذ |
|---|---|---|
| domain/entities · value_objects · aggregates · repositories · services · events · exceptions | الكيانات والقيم والعقود والأحداث والاستثناءات | user.py · email_address.py · user_repository.py · password_policy.py · user_events.py |
| application/commands · queries · handlers · dto · interfaces · services | حالات الاستخدام والتنسيق | register_user.py · get_user.py · user_dto.py |
| infrastructure/persistence/{models,repositories,migrations} · external_services · event_handlers | التنفيذ التقني | models.py · django_user_repository.py · django_password_hasher.py |
| presentation/api/{serializers,views,urls,permissions} | HTTP الرقيق | serializers.py · views.py · permissions.py |
| tests/{unit,integration,acceptance} | اختبارات الوحدة (المشتركة في tests/ على مستوى المشروع) | tests/unit/domain + application |

### 2) مسؤوليات الطبقات (§6.1–6.4) — الملخص الملزم

- **Domain:** الكيانات، القيم، المجاميع، الخدمات، الأحداث، الثوابت، الاستثناءات — **مثال §6.1 محقق حرفياً**: BuildingBlock سيكون Entity بلا استيراد Django Model؛ وUser منفذ كذلك اليوم.
- **Application:** حالات الاستخدام (أمثلة §6.2 توضيحية فقط — لا تنفذ الآن).
- **Infrastructure:** الاستمرارية، عملاء الخارجي، محولات المهام، معالجات الأحداث التقنية.
- **Presentation:** نقاط HTTP، تحقق الطلب، التسلسل، الأذونات، الإصدارات — **رقيقة دائماً**.

### 3) قرار علاقة Django Apps بالوحدات (§8 — مراجعة معمارية موثقة)

**القرار المعتمد:** كل Bounded Context = Django App واحد يحتوي الطبقات الأربع؛ `apps.py` للتسجيل، و`MIGRATION_MODULES` في الإعدادات يعيد توجيه الترحيلات من الموضع الافتراضي إلى `infrastructure/persistence/migrations` — فتنضبط البنية المعمارية دون محاولة Django Models أن تصبح Domain Entities تلقائياً (قاعدة §8 الرابعة).

### 4) قيود إضافية ملزمة (§8)

لا Business Logic في Signals عشوائياً · حدود Transactions صريحة في Application (لا في Views) · منع Circular Imports (آلياً) · الإعدادات قابلة للتقسيم حسب البيئة (منفذ) · التسجيل واضح وقابل للاختبار.

## الاعتماديات

- [clean-architecture-rules.md](clean-architecture-rules.md) · [../../domain-driven-design/module-template.md](../../domain-driven-design/module-template.md).
- [../../domain-driven-design/bounded-contexts.md](../../domain-driven-design/bounded-contexts.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق DDD Module Standards + علاقة Django Apps بالـ Contexts | القالب المطابق للمنفذ + قرار §8 |

## المراجع

1. خطة MVB-PH10.5 (§6، §8).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
