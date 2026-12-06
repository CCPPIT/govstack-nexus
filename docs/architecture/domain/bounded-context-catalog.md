# مواصفة فهرس Bounded Contexts (Bounded Context Catalog)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس السياقات المحصورة وحدودها — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-03 |
| **الخرج المرتبط** | DA-003 — Bounded Context Catalog |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |

## الغرض

توثيق السياقات وحدودها وفق متطلبات §5 السبعة — مع حالة كل سياق وفق قاعدة "الإنشاء عند الاعتماد" (المرحلة 10.5/10.3).

## النطاق

- **يشمل:** قائمة السياقات، شروط الاعتماد، حالة السياق الوحيد المنفذ.
- **لا يشمل:** خريطة العلاقات (DOC-04).

## التفاصيل التقنية

### 1) شروط الاعتماد الإلزامية لكل سياق (§5)

يُعتبر السياق "معتمداً" فقط عند توفر: (1) مسؤولية محددة، (2) Domain Model واضح، (3) Ubiquitous Language موثق، (4) قواعد أعمال معروفة، (5) Use Cases معتمدة، (6) Contracts تفاعل معرفات، (7) حدود تمنع التداخل.

### 2) جدول الفهرس وحالته

| السياق | المسؤولية الأولية | الحالة |
|---|---|---|
| Identity & Access | الهوية والوصول والصلاحيات | ✅ **معتمد ومنفذ** — القالب المرجعي (كامل الشروط 1-7) |
| Government Service Design | تصميم الخدمات الحكومية | 📋 مرشح Core — يُعتمد عند توفر الشروط |
| Building Block Composition · Interoperability · Compliance · Organizations · Providers · Marketplace · Notifications · Audit & Governance · Sandbox · Deployments · Workflows | وفق خريطة 10.5 | 📋 مقترح — **لا يُنشأ بلا الشروط السبعة** (لا مجلدات فارغة) |

### 3) حالة السياق المنفذ (identity_access)

- **اللغة الموحدة:** User · UserStatus (pending_activation/active/suspended/deactivated) · EmailAddress · FullName · PasswordPolicy — الموثقة في DOC-05.
- **النموذج:** User كجذر تجمعة بكائني قيمة وسياسة وحدثين.
- **العقود:** UserRepository (add/get_by_id/get_by_email/exists_by_email) + PasswordHasher.
- **Use Cases:** UC-IA-001 تسجيل مستخدم (RegisterUserCommand/Handler) · UC-IA-002 جلب مستخدم (GetUserQuery/Handler) — مفهرسة في DOC-10.
- **الحدود:** وحدة واحدة بلا أي استيراد عابر للوحدات (مفروض آلياً).

## الاعتماديات

- [domain-classification.md](domain-classification.md) · [../../backend/directory-structure.md](../../backend/directory-structure.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — C-10 (خريطة السياقات).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تعريف Bounded Context Boundaries | شروط الاعتماد السبعة + الفهرس بحالته |

## المراجع

1. خطة MVB-PH10.6 (§5).
2. [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).
