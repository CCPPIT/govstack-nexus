| **عنوان الوثيقة** | مواصفة تكامل Mapper الـ Persistence (Mapper Integration) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-006 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تثبيت كيفية اعتماد مستودعات البنية التحتية على Persistence Mapper المعرف في 10.7.5 — قواعد الاستخدام وتصنيف فشل الترجمة — دون بناء كائنات مجال عشوائياً.

## النطاق

- **يشمل:** تدفق التكامل · قواعد الخرائط السبعة · تصنيف فشل الخرائط الخمسي.
- **لا يشمل:** معايير الترجمة ذاتها (MAP-002/003) · التنفيذ (D-31/D-32).

## التفاصيل التقنية

### 1) تدفق التكامل

Application Use Case → Repository Contract → Django ORM Repository → ORM Query → **Persistence Mapper** → Domain Aggregate — والعكس عند الحفظ (Aggregate → Mapper → Record → ORM).

### 2) قواعد الخرائط السبعة

يُلزم المستودع: **لا بناء Domain Objects بطريقة عشوائية** · استخدام **Mapper معتمد** حصراً · **حفظ الهوية** (MAP-004 — لا هوية جديدة عند الإعادة) · استعادة التجمع **بالكامل** عند الحاجة · **لا تحويل إسقاط قراءة إلى تجمع كامل بلا مبرر** (MAP-013) · **لا تحقق أعمال** داخل Mapper أو Repository · معالجة **بيانات Persistence غير الصالحة بصورة واضحة** (تصنيفية — MAP-014).

### 3) تصنيف فشل الخرائط الخمسي

التفريق الإلزامي بين: **Persistence Record Not Found** (غياب سجل) · **Invalid Persistence State** (حالة سجل غير صالحة) · **Mapping Failure** (فشل ترجمة حقل/VO) · **Unsupported Schema State** (حالة مخطط غير مدعومة) · **Data Integrity Violation** (إخلال سلامة) — متقاطع مع الفئات السبع MAP-014 وبوابة 422≠500.

### 4) اتساق دورة الحياة

المستودع **مالك دورة حياة الـ Persistence وينفذ الترجمة عبر Mapper** بلا افتراض إدراج دائم (MAP-012/ADR-1075-011) — `add()` المرجعي إدراج جديد حصراً.

## الاعتماديات

- [MAP-002/003](../mapper/domain-to-persistence-mapping-standard.md) — معيارا الترجمة.
- [MAP-012](../mapper/persistence-state-handling-specification.md) — ملكية دورة الحياة.
- ADR-1076-005 · ADR-1076-012 · ADR-1075-011.

## معايير القبول

- AC-07: تكامل Mapper موثق (القواعد السبعة + التصنيف الخمسي).
- AC-05: لا بناء كائنات مجال خارج مسار Mapper (REP-004 §3).

## المراجع

1. خطة MVB-PH10.7.6 (§7 تكامل Mapper).
2. [MAP-014](../mapper/mapping-error-handling-standard.md) — فئات أخطاء الترجمة.
3. [repository-decisions](../repository/repository-decisions.md) — C-18 · D-31 · D-32.
