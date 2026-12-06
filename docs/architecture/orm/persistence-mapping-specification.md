# مواصفة الترجمة بين المجال والتخزين (Persistence Mapping Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة Persistence Mapper — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.3-ORM-004 |
| **الخرج المرتبط** | ORM-004 — خطوة 10.7.3.3 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.3 — معايير هندسة Django ORM |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

تثبيت مواصفة الـ Persistence Mapper الذي يحول بين كيان المجال ونموذج ORM في الاتجاهين — مع الحفظ الصارم للثوابت وسلامة التحديثات.

## النطاق

- **يشمل:** عقود الاتجاهين، قواعد الحفظ، قواعد التحديث، مبادئ الـ Mapper الستة.
- **لا يشمل:** كتابة Mappers جديدة (تنفيذ لاحق معتمد — المرجع الحالي: django_user_repository).

## التفاصيل التقنية

### 1) العقود الثنائية (§4.3)

```
Domain Entity → ORM Model   (to_persistence — للكتابة)
ORM Model → Domain Entity   (to_domain — للقراءة/إعادة البناء)
```
النمط المرجعي المنفذ: `to_entity(record)` و`to_record(entity)` داخل django_user_repository — ترجمة حقل بحقل صريحة (Selective Mapping القائم — C-14)، والأسلوب الثابت/المستقل إلزامي الاستبدال به بأسلوب الخطة عند اعتماد Mappers مستقلة (→ ADR-1073-003).

### 2) قواعد الحفظ الصارمة

الترجمة **تحفظ ثوابت المجال** عند إعادة البناء (بناء عبر المصانع/الـ VOs — لا حقن حالة خام)؛ التعديل **لا يكتب فوق حقول Persistence غير ذات علاقة** عرضاً (تحديث حقلي target حصراً — لا save(model) شامل بلا قصد موثق).

### 3) مبادئ Mapper الستة (امتداد 10.7.1 DOC-07)

لا وراثة Models · لا أسماء أعمدة في المجال · لا QuerySets خارج البنية التحتية · بناء عبر المصانع · ترجمة صريحة مكتوبة الاتجاهين · **اختبار الاتجاهين** (domain→record وrecord→domain — يفصّلها ORM-015).

## الاعتماديات

- [domain-orm-separation-standard.md](domain-orm-separation-standard.md) · [../infrastructure/domain-mapping-strategy.md](../infrastructure/domain-mapping-strategy.md).
- [../../decisions/ADR-1073-003-persistence-mapping-strategy.md](../../decisions/ADR-1073-003-persistence-mapping-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مواصفة الترجمة | الاتجاهان + قواعد الحفظ/التحديث + المبادئ |

## المراجع

1. خطة MVB-PH10.7.3 (§4.3).
2. [../../decisions/ADR-1073-003-persistence-mapping-strategy.md](../../decisions/ADR-1073-003-persistence-mapping-strategy.md).
