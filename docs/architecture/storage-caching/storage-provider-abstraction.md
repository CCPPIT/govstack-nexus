# مواصفة تجريد مزودي التخزين (Storage Provider Abstraction)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تجريد مزودي التخزين |
| **معرف الوثيقة** | MVB-PH10.7.13-SC-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §32) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.13 |

## الغرض

تقنين منفذ التخزين الداخلي ومحولاته — بحيث **يدعم طبقة التخزين استبدال المزود دون تغيير منطق الأعمال** (حرفياً §5.3) — ويكشف المنفذ **العمليات التي يتطلبها التطبيق حصراً** (حرفياً §5.3).

## النطاق

العقد التوضيحي حرفياً §6 — **"توضيح معماري لا تنفيذ معتمد"**:

```python
from dataclasses import dataclass
from typing import BinaryIO, Protocol

@dataclass(frozen=True)
class StorageObject:
    object_key: str
    content_type: str
    size_bytes: int

class ObjectStoragePort(Protocol):
    def upload(self, file: BinaryIO, object_key: str, content_type: str) -> StorageObject: ...
    def download(self, object_key: str) -> BinaryIO: ...
    def delete(self, object_key: str) -> None: ...
    def exists(self, object_key: str) -> bool: ...
```

## التفاصيل التقنية

**متطلبات العقد الأحدى عشر حرفياً §6:** سلوك رفع صريح · سلوك تنزيل صريح · سلوك حذف صريح · معرفات كائنات معرفة · فئات أخطاء معرفة · حدود أحجام معرفة · سلوك أنواع محتوى معرف · سلوك بث (streaming) معرف · سلوك مهلة معرف · سلوك تحكم وصول معرف · توافق مزودين معرف — **وقاعدة المنفذ الحرفية: "تجنب إضافة عمليات بلا حالة استخدام أعمال موثقة"**.

**الأسلوب الموحد:** ABC/Protocol وفق معايير العقود المعتمدة (REP-001/UOW-002/QS-005) — والعقد **مثيل حرفي لنمط ObjectStoragePort المعلن بEA-004** (عقد المنفذ الداخلي §5 من 10.7.12) — الاستقرار قيد حاكم: تغيير المزود لا يغير العقد — وقدرات المزود الواسعة بعقود قدرات صريحة (اتساق التوافقية الثلاثية EA-005).

**الموضع:** وفق نموذج الملكية (EA-003 — لا وحدة تكامل عنق-زجاجة) — **لا حزمة تخزين تُنشأ الآن** (§31/D-39) — والتنفيذ عند أول حالة استخدام معتمدة.

## الاعتماديات

[EA-004](../external-adapters/internal-port-contract-specification.md) — العقد الجذر · [REP-001/002](../repository-implementation/repository-contract-standards.md) — معايير العقود · [ADR-10713-003](../../decisions/ADR-10713-003-storage-provider-abstraction.md) · [ADR-10713-004](../../decisions/ADR-10713-004-object-storage-provider-selection.md) · [SC-004](object-storage-provider-assessment.md).

## معايير القبول

- AC-03: عقود تخزين مستقلة عن المزودين موصفة (العقد أعلاه + الأحدى عشر).
- AC-04: خيارات مزودي التخزين مقيَّمة ([SC-004](object-storage-provider-assessment.md)).
- الحالة: Proposed — Pending Approval (بوابة §32).

## المراجع

MVB-PH10.7.13 §5.3 · §6 · C-25/C-26 · EA-004 · D-39.
