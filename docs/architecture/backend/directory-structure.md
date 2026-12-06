# مواصفة بنية مجلدات الـ Backend (Backend Directory Structure)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بنية مجلدات الـ Backend — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-02 |
| **الخرج المرتبط** | BE-002 — Backend Directory Structure |
| **الإصدار / الحالة** | 1.0 — Proposed (مطابق للتنفيذ الفعلي) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

اعتماد تنظيم ملفات الـ Backend ومطابقته للتنفيذ الفعلي — بصيغة Target Structure مع قاعدة "الإنشاء عند الاعتماد" الصريحة، لا أمراً بإنشاء مجلدات فارغة.

## النطاق

- **يشمل:** الشجرة الفعلية، موضعها في المستودع، خريطة السياقات المقترحة وحالتها.
- **لا يشمل:** معايير بناء كل وحدة (DOC-04).

## التفاصيل التقنية

### 1) الموضع الفيزيائي (تسويتا C-01/C-05 قائمتان وتعاد الإشارة إليهما)

المواصفة تعرض `backend/` بجذر المستودع؛ **التنفيذ الفعلي والمعتمد**: `apps/backend/` — حد منطقي في التوثيق بلا موضع فيزيائي ثانٍ. أي نقل مستقبلي يتطلب ADR.

### 2) الشجرة الفعلية المعتمدة

```
apps/backend/
├── config/            # __init__ · settings/{base,development,testing,production}.py · urls · asgi · wsgi · celery
├── modules/           # وحدات المجال — الدليل الوحيد المنفذ: identity_access (قالب مرجعي كامل)
├── shared/            # النواة المشتركة: domain · application(إعداد) · infrastructure · api · exceptions · utilities
├── workers/           # tasks/ (health_tasks) — أساس Celery بلا مهام أعمال
├── tests/             # unit/ (domain · application · api) · architecture/ (اختبارات الحدود — جديد 10.5)
├── manage.py · pyproject.toml · README.md
```

### 3) خريطة Bounded Contexts المقترحة وحالتها (§7)

| السياق | المسؤولية الأولية | الحالة |
|---|---|---|
| Identity & Access | إدارة الهوية والوصول | ✅ **منفذ** (القالب المرجعي) |
| Organizations | ملفات الجهات الحكومية | 📋 معتمد مقترح — يُنشأ عند اعتماد نطاقه |
| Providers · Marketplace Catalog · Building Blocks · Service Design · Interoperability · Compliance · Sandbox · Deployments · Workflows · Notifications · Audit & Governance | وفق جدول §7 | 📋 مقترحة — **لا يُنشأ أي منها بلا مسؤولية حقيقية** (§5 Architecture Note + قاعدة 10.3) |

القائمة ليست نهائية: حدود كل Context وعلاقاته تتحقق قبل اعتماده (Bounded Context Strategy موثقة في docs/domain-driven-design/).

### 4) قاعدة الإنشاء عند الاعتماد (إلزامية)

لا يُنشأ مجلد وحدة أو Django App بلا: مسؤولية معتمدة، حد نطاقي موثق، ومحتوى فعلي — المجلدات الفارغة ليست إنجازاً معمارياً (§22 أثناء التنفيذ، حرفياً).

## الاعتماديات

- [backend-architecture.md](backend-architecture.md) · [ddd-module-standards.md](ddd-module-standards.md).
- [../../repository/repository-architecture.md](../../repository/repository-architecture.md) — تسويات C-01/C-05.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق Directory Structure | الشجرة الفعلية + خريطة السياقات + قاعدة الإنشاء |

## المراجع

1. خطة MVB-PH10.5 (§5، §7).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
