# معيار تنظيم نماذج ORM (ORM Model Organization Standard)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار تنظيم نماذج ORM داخل الوحدات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.3-ORM-002 |
| **الخرج المرتبط** | ORM-002 — خطوتا 10.7.3.1/10.7.3.2 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.3 — معايير هندسة Django ORM |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

تثبيت موقع نماذج ORM داخل البنية التحتية للسياق المالك، وبنية المجلد المقترحة، واصطلاحات التسمية الست — مع تسوية تنظيم الوحدة المرجعية القائمة.

## النطاق

- **يشمل:** الموقع، البنية المقترحة، التسمية الست، تسوية C-16، تأجيل D-29.
- **لا يشمل:** تسجيل تطبيقات Django أو استكشاف ترحيلات فعلياً (D-29 — تنفيذ لاحق معتمد).

## التفاصيل التقنية

### 1) موقع النماذج (§3.1)

نماذج ORM داخل طبقة Infrastructure للسياق المالك حصراً — البنية المقترحة للوحدات الجديدة الكبيرة:

```
backend/modules/organizations/
├── domain/          (entities · value_objects · repositories · services)
├── application/     (commands · queries · handlers)
├── infrastructure/
│   └── persistence/
│       ├── models/          organization_model.py · organization_member_model.py
│       ├── repositories/    تنفيذ عقود المجال
│       ├── mappers/         ترجمة المجال ↔ ORM
│       └── migrations/      ترحيلات السياق
├── presentation/    (api)
└── tests/
```

### 2) تسوية C-16 — الوحدة المرجعية القائمة

identity_access تنظم نماذجها في `persistence/models.py` ملفاً واحداً (UserModel) — **يبقى كما هو** (سابقة C-13: تنظيم أبسط مسموح للوحدات الصغيرة)؛ معيار `models/` الحزمة (ملف لكل نموذج بلاحقة `_model.py`) **إلزامي للوحدات الجديدة الكبيرة متعددة النماذج**، والاختيار يوثق في وحدة أصحابها.

### 3) تأجيل D-29 — تسجيل التطبيق واستكشاف الترحيلات

المواصفة تقرر حرفياً: "تسجيل تطبيق Django واستكشاف الترحيلات يجب التحقق منهما قبل التنفيذ" — **التحقق الفعلي (app registration + migration discovery لنمط models/ الحزمة) مؤجل D-29** إلى subphase التنفيذ المعتمدة (10.7.4 وما بعدها)؛ التوجيه القائم MIGRATION_MODULES (10.5) يعمل للنمط الحالي.

### 4) اصطلاحات التسمية الست (§3.2)

| العنصر | الاصطلاح | المثال |
|---|---|---|
| ملف Python | snake_case + لاحقة `_model.py` | organization_model.py |
| صنف Model | PascalCase + لاحقة Model | OrganizationModel |
| حقل | snake_case | legal_name |
| مفتاح أجنبي | snake_case باسم العلاقة | organization |
| related_name | snake_case جمع | members |
| Manager مخصص / طريقة استعلام | PascalCase / snake_case | OrganizationManager / get_active_organizations |

**المحظور تسمية**: Data · Record · Item · Object · Info — والأسماء تصف مفهوم Persistence والسياق المالك. المطابقة القائمة: UserModel بالاصطلاح حرفياً.

## الاعتماديات

- [../domain/bounded-context-catalog.md](../domain/bounded-context-catalog.md) — السياقات المالكة.
- [../../decisions/ADR-1073-001-orm-model-organization.md](../../decisions/ADR-1073-001-orm-model-organization.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تنظيم النماذج + اصطلاحات التسمية | §1/§2/§3/§4 (AC-03/04 §20) |

## المراجع

1. خطة MVB-PH10.7.3 (§3).
2. [../../decisions/ADR-1073-001-orm-model-organization.md](../../decisions/ADR-1073-001-orm-model-organization.md).
