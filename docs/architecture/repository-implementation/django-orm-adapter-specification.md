| **عنوان الوثيقة** | مواصفة محول Django ORM للمستودعات (Django ORM Adapter) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-005 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تثبيت طريقة تنفيذ عقود المستودعات داخل Infrastructure Layer عبر Django ORM — المكونات والمسؤوليات والمحظورات — بالاستناد إلى المرجع المعتمد.

## النطاق

- **يشمل:** مكونات المحول الستة · مسؤولياته التسع · محظوراته · الهيكلية المقترحة ووضعها الحقيقي.
- **لا يشمل:** إنشاء محولات جديدة (D-32 — §23) · معايير Mapper (REP-006/MAP-002).

## التفاصيل التقنية

### 1) المكونات الستة

Repository Contract (طبقة أعلى) · Django ORM Repository · Persistence Mapper · ORM Models · Query Optimization Strategy · Error Translation Layer — مع Integration المستودع للعقد عبر أساس `DjangoRepository` المشترك (to_entity/to_record إلزاميان لكل مستودع).

### 2) مسؤوليات المحول التسع

تنفيذ العقد · استدعاء ORM · تحميل سجلات Persistence · تمرير البيانات إلى Mapper · إعادة Domain Aggregates · تحويل التجمعات إلى سجلات · تنفيذ الحفظ · ترجمة أخطاء Persistence · تطبيق تحسينات الاستعلام المطلوبة.

### 3) المحظورات

**لا قواعد أعمال** و**لا انتقالات حالة مجال** داخل المحول — الترجمة بلا قرارات (MAP-001)؛ لا QuerySets تُعاد لأعلى (REP-002)؛ لا Commit مستقل (REP-010)؛ لا Raw SQL بلا مبرر موثق (§18).

### 4) الهيكلية المقترحة — وضعها الحقيقي

هيكلية الخطة §5.2 (domain/repositories · application/commands,queries,handlers · infrastructure/persistence/{models,mappers,repositories,queries}) **مقترح توضيحي — ليس أمر إنشاء المجلدات أو الملفات الآن**؛ البنية القائمة تطابقها بالمرجع `identity_access` (domain/repositories · application/{commands,queries,dto} · infrastructure/persistence/{models,repositories}) — وحزمة `mappers/` تنشأ لكل وحدة معقدة وفق C-18/D-31.

## الاعتماديات

- [MAP-002](../mapper/domain-to-persistence-mapping-standard.md) — معيار الترجمة صعوداً وهبوطاً.
- [ORM-001](../orm/structural-position-standard.md) — الموضع البنيوي للنماذج.
- ADR-1076-004 · ADR-1076-012.

## معايير القبول

- AC-04: حدود محول ORM موثقة (المكونات + المحظورات).
- AC-20: المرجع `DjangoUserRepository` كما هو — لا محولات جديدة (§23).

## المراجع

1. خطة MVB-PH10.7.6 (§5 محول Django ORM).
2. [repository-decisions](../repository/repository-decisions.md) — C-14 · C-18 · D-31 · D-32.
3. المرجع: `infrastructure/persistence/repositories/django_user_repository.py` + `shared/infrastructure/base.py`.
