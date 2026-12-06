# مواصفة الترجمة من المجال إلى Persistence (Domain-to-Persistence Mapping Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مسؤوليات الترجمة وقواعدها — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.4-PM-002 |
| **الخرج المرتبط** | PM-002 — خطوة 10.7.4.2/3 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.4 — تصميم نموذج Persistence |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

تثبيت مسار الترجمة ثنائي الاتجاه ومصفوفة مسؤوليات مفاهيم المجال وقواعد الترجمة الست.

## النطاق

- **يشمل:** المسارين، المصفوفة السباعية، القواعد.
- **لا يشمل:** تنفيذ Mappers (→ 10.7.5 Mapper Engineering).

## التفاصيل التقنية

### 1) المسارا الترجمة (§4.1)

```
مباشر:  Domain Model → Persistence Mapper → Django ORM Model → PostgreSQL Table
عكسي:   PostgreSQL Table → Django ORM Model → Persistence Mapper → Domain Model
```

### 2) مصفوفة مسؤوليات مفاهيم المجال (§4.2)

| مفهوم المجال | مسؤولية Persistence |
|---|---|
| Aggregate Root | سجل Persistence الجذري |
| Entity | تمثيل منفصل أو مضمّن |
| Value Object | حقول مضمّنة أو تمثيل مهيكل |
| Domain Event | **يخزن فقط عند متطلب** (§19 — D-20) |
| Domain Service | لا جدول تلقائي |
| Repository | يحمّل ويحفظ التجمعات |
| Domain Invariant | فرض مجالي + قيود قاعدة ملائمة |

### 3) القواعد الست (§4.3)

لا وراثة Django Model للكيانات · لا كائنات ORM لخدمات المجال · **حفظ تحقق كائنات القيمة أثناء الترجمة** (EmailAddress/FullName تفحصان عند كل إعادة بناء) · تحميل التجمعات وفق متطلبات اتساقها · **لا تحميل كامل للتجمعات دون حاجة** (القراءات → Query Services) · لا ترجمة سلوك يغير حالة الأعمال صمتاً (الانتقالات عبر أساليب المجال حصراً).

## الاعتماديات

- [../orm/persistence-mapping-specification.md](../orm/persistence-mapping-specification.md) — عقود الاتجاهين (10.7.3).
- [../../decisions/ADR-1074-002-entity-persistence-strategy.md](../../decisions/ADR-1074-002-entity-persistence-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| ترجمة المجال→Persistence | المساران + المصفوفة + القواعد (AC-01 §25) |

## المراجع

1. خطة MVB-PH10.7.4 (§4).
2. [aggregate-persistence-mapping.md](aggregate-persistence-mapping.md) — PM-003.
