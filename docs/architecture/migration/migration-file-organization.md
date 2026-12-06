| **عنوان الوثيقة** | تنظيم ملفات الترحيل (Migration File Organization) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-003 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت مكان ملفات الترحيل وتنظيمها بما يتوافق مع بنية Django App المعتمدة — وحماية Migration Graph من العبث اليدوي.

## النطاق

- **يشمل:** الموقع المعتمد (C-20) · الشكل المفاهيمي · قواعد عدم العبث.
- **لا يشمل:** إنشاء ملفات جديدة (§24) · تسمية الملفات (MIG-004).

## التفاصيل التقنية

### 1) الموقع المعتمد

`migrations/` داخل `infrastructure/persistence/` لكل وحدة — المرجع القائم: `identity_access/infrastructure/persistence/migrations/{__init__.py, 0001_initial.py}` مع توجيه **MIGRATION_MODULES** في الإعدادات (قيد C-20 — متسق مع D-29 وتسجيل التطبيقات).

### 2) الشكل المفاهيمي

```
modules/<context>/infrastructure/persistence/
├── models.py
└── migrations/
    ├── __init__.py
    ├── 0001_initial.py
    └── 0002_add_organization_status.py
```

هيكلية الخطة §4.2 توضيحية — الوضع القائم يطابقها بالمرجع؛ كل وحدة جديدة تنشئ مجلد ترحيلاتها عند subphase تنفيذها المعتمدة (D-33).

### 3) قواعد عدم العبث

**لا يُنصح بنقل ملفات الترحيل يدوياً أو إعادة تسميتها بعد اعتمادها دون تقييم آثار ذلك على Migration Graph** (حرفياً §4.2) — الاعتماديات بالأسماء ضمن `dependencies`؛ أي نقل/إعادة تسمية يفكك الرسم البياني ويكرر التطبيق أو يفقد التاريخ.

## الاعتماديات

- [MIG-006](dependency-governance.md) — إدارة Migration Graph والاعتماديات.
- [ORM-002](../orm/model-organization-standard.md) — تنظيم النماذج المرافق (C-16/D-29).
- ADR-1077-002 · C-20.

## معايير القبول

- AC-03: تنظيم ملفات الترحيل محدد (الموقع + الشكل + قواعد العبث).
- AC-22: المجلد القائم وحده كما هو — ملف واحد 0001_initial.py (§24).

## المراجع

1. خطة MVB-PH10.7.7 (§4.2 ملفات الترحيل).
2. [repository-decisions](../repository/repository-decisions.md) — C-20 · D-29 · D-33.
3. المرجع: `identity_access/infrastructure/persistence/migrations/`.
