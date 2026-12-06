# مواصفة عقود الاستعلام (Query Contract Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة عقود الاستعلام |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-005 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

تعريف **عقود خدمات الاستعلام الصريحة** — مدخلات مرشحة ومخرجات DTO — بنفس انضباط عقود المستودعات (REP-001) وموقعها (C-19) (§7).

## النطاق

العقد **مثال توضيحي معماري فقط — ليس تنفيذاً معتمداً ولا عقداً نهائياً** (حرفياً §7) — لا كود جديد (D-32/D-36).

## التفاصيل التقنية

### 1) العقد التوضيحي (§7 حرفياً بالبنية)

```python
from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class BuildingBlockCatalogItem:
    id: str
    name: str
    category: str
    version: str
    publication_status: str

@dataclass(frozen=True)
class CatalogFilters:
    category: str | None = None
    publication_status: str | None = None
    search_term: str | None = None

class BuildingBlockCatalogQueryService(Protocol):
    def list_catalog(
        self,
        filters: CatalogFilters,
    ) -> list[BuildingBlockCatalogItem]: ...
```

**هذا مثال توضيحي معماري فقط — ليس تنفيذاً معتمداً ولا عقداً نهائياً** (حرفياً §7).

### 2) متطلبات العقد الثمانية (§7 حرفياً)

1. **مدخلات صريحة** (Explicit input parameters) — لا إكسات قاموس خام.
2. **مخرجات DTO صريحة** — لا كائنات ORM.
3. **مرشحات مُتحققاً** (Validated filters) — allowlist وقيم مقيدة (QS-009).
4. **فرز متوقع** (Predictable sorting) — حقول معتمدة وترتيب حاسم (QS-010).
5. **سلوك ترقيم معرف** (Defined pagination behavior) — QS-011.
6. **توقعات تخويل واضحة** — من يرى ماذا قبل الاستدعاء.
7. **سلوك أخطاء موثق** — أخطاء التحقق/التخويل لا استثناءات بنية خام.
8. **لا كائنات ORM مسربة** — Protocol يرجع DTOs حصراً.

### 3) الموقع والأسلوب

العقود في **طبقة التطبيق** (C-19/ADR-1076-001) بأسلوب **ABC/Protocol** الموحد (نمط UserRepository) — التنفيذ في البنية عبر المحولات (نمط DjangoUserRepository — C-14/C-18) عند التفعيل (D-32/D-36) — نسخة موثوقة واحدة لكل عقد.

## الاعتماديات

- [../repository-implementation/repository-contract-standards.md](../repository-implementation/repository-contract-standards.md) — REP-001/REP-002.
- [../unit-of-work/unit-of-work-contract-specification.md](../unit-of-work/unit-of-work-contract-specification.md) — نمط العقد التوضيحي الموحد.
- [ADR-10710-005](../../decisions/ADR-10710-005-query-contract-design.md).

## معايير القبول

- AC-06: عقود الاستعلام محددة صراحة (البروتوكول التوضيحي + المتطلبات الثمانية).
- AC-07: حدود DTO موثقة (الإرجاع DTOs حصراً — QS-006).

## المراجع

1. مواصفة المرحلة 10.7.10 (§7).
2. [ADR-10710-005](../../decisions/ADR-10710-005-query-contract-design.md) · [ADR-10710-006](../../decisions/ADR-10710-006-dto-projection-strategy.md).
