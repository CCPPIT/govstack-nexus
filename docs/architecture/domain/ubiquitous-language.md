# قاموس اللغة الموحدة (Ubiquitous Language Glossary)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قاموس اللغة الموحدة بين الفريق والخبراء — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-05 |
| **الخرج المرتبط** | DA-005 — Ubiquitous Language Glossary |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق المصطلحات المشتركة بين الفريق والخبراء — منفصلاً بين **المصطلحات المعتمدة المنفذة** و**المرشحة** (لا تُستخدم في الكود قبل اعتمادها).

## النطاق

- **يشمل:** المصطلحات المعتمدة (من الكود القائم) والمرشحة وسياسات القاموس.
- **لا يشمل:** نصوص الواجهة (قواميس @nexus/i18n).

## التفاصيل التقنية

### 1) المصطلحات المعتمدة المنفذة (من identity_access والنواة)

| المصطلح | المعنى المعتمد | الموضع |
|---|---|---|
| مستخدم (User) | شخص مسجل في المنصة له حساب دورة حياة | entities/user.py |
| حالة الحساب (UserStatus) | pending_activation · active · suspended · deactivated | enums/user_status.py |
| البريد (EmailAddress) | كائن قيمة يحمل تنسيق بريد صالح | value_objects/email_address.py |
| الاسم الكامل (FullName) | كائن قيمة: أول + أخير بحروف صالحة | value_objects/full_name.py |
| سياسة كلمة المرور (PasswordPolicy) | قواعد القوة (طول + رقم + حرف كبير) | services/password_policy.py |
| تسجيل (Register) | إنشاء حساب جديد بحالة انتظار التفعيل | User.register (مصنع) |
| حدث المجال (Domain Event) | حقيقة وقعت (UserRegisteredEvent...) | events/user_events.py |
| أمر / استعلام (Command/Query) | طلب تغيير حالة / طلب قراءة | application/commands · queries |
| المستودع (Repository) | عقد عزل التخزين | domain/repositories |
| التجمعة / جذرها (Aggregate/Root) | حد اتساق ونقطة التحكم | AggregateRoot |

### 2) المصطلحات المرشحة (غير معتمدة — لا كود بها)

GovernmentService · ServiceBlueprint · ServiceRequirement · BuildingBlock · Compatibility · ComplianceScore · Provider · Organization — تُعتمد عند اعتماد سياقاتها (DOC-03) ولا تظهر في الكود قبل ذلك.

### 3) سياسات القاموس

1. المصطلح الواحد معنى واحد عبر الكود والتوثيق والواجهة (لا "Account" و"User" للمفهوم نفسه).
2. أي مصطلح جديد يدخل القاموس **قبل** دخول الكود.
3. المصطلح المرشح لا يعرف داخل سياق آخر (حدود السياقات).

## الاعتماديات

- [bounded-context-catalog.md](bounded-context-catalog.md) · [ddd-strategy.md](ddd-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| إنشاء Ubiquitous Language Glossary | القاموس بفصله الثنائي + السياسات |

## المراجع

1. خطة MVB-PH10.6 (§3.2).
2. [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).
