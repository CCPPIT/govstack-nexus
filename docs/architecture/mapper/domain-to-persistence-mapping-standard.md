# معيار الترجمة من المجال إلى Persistence (Domain-to-Persistence Mapping Standard)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار اتجاه الكتابة وتنظيم وحدات Mapper — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.5-MAP-002 |
| **الخرج المرتبط** | MAP-002 — خطوتا 10.7.5.1/10.7.5.2 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.5 — هندسة Mapper بين المجال والتخزين |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

تثبيت اتجاه الترجمة الكتابي بتحويلات الحقول الصريحة، وتنظيم وحدات Mapper، مع تسوية تنظيم الوحدة المرجعية (C-18).

## النطاق

- **يشمل:** الاتجاه، مثال التحويل، تنظيم الوحدات، تسوية C-18.
- **لا يشمل:** كتابة Mapper جديد (§26 — NOT AUTHORIZED)؛ تسجيل التطبيقات (D-29/D-31).

## التفاصيل التقنية

### 1) اتجاه الكتابة (§5.1)

```
كيان مجال Organization → Organization Mapper → نموذج ORM Organization
```

التحويلات صريحة حقل بحقل (مثال الخطة): `organization_id → id` · `legal_name → legal_name` · `status → status` · `created_at → created_at` — **لا استنتاج انعكاسي ولا إطار ترجمة عام (reflection) إلا بمتطلب مقاس** (§19: الترجمة الصريحة مفضلة لوضوحها وحفظ دلالات المجال).

### 2) تنظيم وحدات Mapper (§4)

النمط المقترح للوحدات الكبيرة: `infrastructure/persistence/mappers/` بحزمة `__init__.py` وملف لكل تجمع (`organization_mapper.py` · `organization_address_mapper.py` · `organization_membership_mapper.py`) — **مواءمته مع تسجيل التطبيق واستكشاف الترحيلات وفق الاستراتيجية المعتمدة** (سلم D-29).

### 3) تسوية C-18 — الوحدة المرجعية القائمة

identity_access تنفذ الترجمة **داخل المستودع** (`to_entity`/`to_record` في DjangoUserRepository — ترجمة حقلية صريحة مطابقة لمعايير §19) — **تبقى كما هي** (امتداد C-14/C-16: التنظيم الأبسط للوحدات الصغيرة)؛ حزمة `mappers/` المستقلة **المعيار للوحدات المعقدة متعددة التجمعات** — والاختيار يوثق في وحدة أصحابها؛ وحدة mapper مستقلة تنشئ عند أول وحدة معقدة معتمدة (D-31 — لا ملفات الآن).

## الاعتماديات

- [../orm/orm-model-organization-standard.md](../orm/orm-model-organization-standard.md) — البنية الأم.
- [../../decisions/ADR-1075-002-mapping-direction-strategy.md](../../decisions/ADR-1075-002-mapping-direction-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اتجاهات الترجمة معرفة | §1/§2/§3 (AC-03 §24) |

## المراجع

1. خطة MVB-PH10.7.5 (§4، §5، §19).
2. [../../decisions/ADR-1075-002-mapping-direction-strategy.md](../../decisions/ADR-1075-002-mapping-direction-strategy.md).
