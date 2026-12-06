# مواصفة عقود المنافذ الداخلية (Internal Port Contract Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة عقود المنافذ الداخلية |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-004 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

توثيق **عقود كل Port** — المتطلبات الاثنا عشر واستقرار العقد وقدرات المزود عبر عقود صريحة (§5).

## النطاق

تصميم العقود — **المثال توضيحي معماري وليس تنفيذاً معتمداً** (حرفياً §5) — لا Ports فعلية (§28/D-38) — الأسلوب الموحد: ABC/Protocol (نمط UserRepository/UOW-002/QS-005).

## التفاصيل التقنية

### 1) المثال التوضيحي — ObjectStorage Port (§5 حرفياً بالبنية)

```python
from dataclasses import dataclass
from typing import Protocol, BinaryIO

@dataclass(frozen=True)
class StoredObject:
    object_key: str
    content_type: str
    size_bytes: int

class ObjectStoragePort(Protocol):
    def upload(self, file: BinaryIO, object_key: str, content_type: str) -> StoredObject: ...
    def delete(self, object_key: str) -> None: ...
    def exists(self, object_key: str) -> bool: ...
```

**هذا مثال توضيحي معماري — ليس تنفيذاً معتمداً** (حرفياً §5).

### 2) متطلبات العقد الاثنا عشر (§5 حرفياً)

كل Port يعرّف: **الغرض** · **العمليات المدعومة** · **عقد المدخلات** · **عقد المخرجات** · **عقد الأخطاء** · **متطلبات المصادقة** · **توقعات المهلة** · **سلوك Idempotency حيث ملائم** · **أمان إعادة المحاولة** · **دورة حياة الموارد** · **متطلبات الملاحظة** · **التصنيف الأمني**.

### 3) استقرار العقد والقدرات

- **العقود الداخلية تبقى مستقرة عند تغيير المزود الكامن** (حرفياً §5) — المزود يتغير والعقد ثابت.
- **القدرات الخاصة-بالمزود تكشف عبر عقود قدرات صريحة لا افتراضات خفية** (حرفياً §5) — اتساق التوافقية الثلاثية (EA-005 §7.3 — Interface/Capability/Compliance).

## الاعتماديات

- [../repository-implementation/repository-contract-standards.md](../repository-implementation/repository-contract-standards.md) — REP-001/002 (نمط العقود).
- [../query-services/query-contract-specification.md](../query-services/query-contract-specification.md) — QS-005 (أسلوب العقود القرائية الموحد).
- [ADR-10712-004](../../decisions/ADR-10712-004-internal-port-contract-design.md).

## معايير القبول

- AC-04: عقود التطبيق-إلى-المحول معرفة (المثال + الاثنا عشر + الاستقرار).
- AC-05: مسؤوليات المحول موثقة (§6 — EA-005 المرافقة).

## المراجع

1. مواصفة المرحلة 10.7.12 (§5، §6).
2. [ADR-10712-004](../../decisions/ADR-10712-004-internal-port-contract-design.md).
