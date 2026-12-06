# مواصفة طبقة Application (Application Layer Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة طبقة Application ومسؤولياتها — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-09 |
| **الخرج المرتبط** | DA-009 — Application Layer Specification |
| **الإصدار / الحالة** | 1.0 — Proposed (مطابق للتنفيذ المرجعي) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد مسؤوليات طبقة Application الثمانية ونموذج النتائج وسياقات الأمن — لا تملك قواعد الأعمال الجوهرية بدلاً من Domain، بل تنسقها.

## النطاق

- **يشمل:** المسؤوليات الثمانية، نموذج النتائج (§14)، مسؤوليات الأمن (§15).
- **لا يشمل:** عقود الأوامر التفصيلية (DOC-11).

## التفاصيل التقنية

### 1) المسؤوليات الثمانية (§7) — الخريطة للتنفيذ المرجعي

| المسؤولية | التنفيذ المرجعي (RegisterUserHandler) |
|---|---|
| استقبال طلب Use Case | handle(RegisterUserCommand) — مدخلات dataclass frozen |
| التحقق من الصلاحيات عبر سياسات | Permissions في Presentation اليوم؛ سياسات Application عند أول عملية محمية (قاعدة موثقة) |
| تحميل Aggregates المطلوبة | عبر عقد المستودع (واجهة حصراً) |
| استدعاء Domain Behavior | User.register + سياسة كلمة المرور + كائنات القيمة |
| إدارة Transaction Boundary | وحدة الذرية في المعالج (DOC-14) |
| الحفظ عبر Repository Contracts | user_repository.add(user) |
| نشر الأحداث وفق استراتيجية | collect_events بعد الحفظ (Outbox عند أول حاجة — D-20) |
| إرجاع Result مناسب | DTO (UserDTO.from_entity) أو استثناء مصنّف |

### 2) نموذج النتائج المعتمد (§14) — استثناءات مصنّفة لا Result wrapper

التصنيف السباعي يحققه **شجرة الاستثناءات المنفذة NexusError** (shared/exceptions/base.py) — الفصل بين Domain Exceptions وHTTP محقق عبر (code · user_message · http_status) على الصنف ومعالج موحد:

| فئة §14 | الاستثناء المنفذ | HTTP |
|---|---|---|
| Success Result | إرجاع DTO | 200/201 |
| Validation Failure | ValidationError (details) | 422 |
| Business Rule Violation | DomainError / استثناءات المجال | 400/409 |
| Resource Not Found | NotFoundError | 404 |
| Conflict | ConflictError | 409 |
| Authorization Failure | PermissionDeniedError | 403 |
| Infrastructure Failure | 500 عبر المعالج الموحد — رسالة آمنة | 500 |

قاعدة: **لا Stack Traces ولا تفاصيل Database ولا Secrets للمستهلك** (معالج 10.5).

### 3) مسؤوليات الأمن في الطبقة (§15)

Actor Context يمرر كمدخلات صريحة للأوامر عند أول عملية مصادَقة · سياسات التفويض في Application لا في Frontend (إخفاء زر ليس تفويضاً) · Tenant Boundary **لا يُفترض الآن** قبل اعتماد Multi-Tenancy (قيد صريح) · Input Trust Boundary: كل مدخل خام يتحقق عند الدخول (VOs).

## الاعتماديات

- [command-query-contracts.md](command-query-contracts.md) · [transaction-strategy.md](transaction-strategy.md).
- [../../backend/error-handling.md](../../backend/error-handling.md) — الخريطة إلى HTTP.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Application Layer Responsibilities | الثمانية + نموذج النتائج + الأمن |

## المراجع

1. خطة MVB-PH10.6 (§7، §14، §15).
2. [../../../apps/backend/modules/identity_access/application/commands/register_user.py](../../../apps/backend/modules/identity_access/application/commands/register_user.py).
