| **عنوان الوثيقة** | تصميم واجهات المستودعات (Repository Interface Design) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-003 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تحديد قواعد تصميم واجهات المستودعات التفصيلية — التوقيعات ودلالات الغياب والحفظ والإزالة والتسمية — بالاستناد إلى المرجع المعتمد والمثال التوضيحي في خطة المرحلة.

## النطاق

- **يشمل:** المرجع المعتمد · دلالات Not Found · قواعد التوقيع والتسمية · المثال التوضيحي.
- **لا يشمل:** عقود جديدة الآن (D-32 — §23) · دلالات الحفظ/الحذف الكاملة (REP-008).

## التفاصيل التقنية

### 1) المرجع المعتمد — UserRepository

عقد في طبقة المجال بأربع عمليات فقط: `add(user) -> None` (جديد حصراً) · `get_by_id(user_id: UUID) -> User` · `get_by_email(email: EmailAddress) -> User` · `exists_by_email(email) -> bool` — أنواع المجال الصرفة في التواقيع.

### 2) دلالات Not Found — صريحة لا غامضة

الغياب **يرفع خطأ مجال موحداً** (`UserNotFoundError` الممتد لـ `NotFoundError` برمز `USER_NOT_FOUND`) — لا قيم None غامضة ولا استثناءات `DoesNotExist` خام تصل لأعلى (ترجمة REP-013/ADR-1076-012).

### 3) قواعد التوقيع والتسمية

- **تواقيع خالية من أنواع ORM** — أنواع المجال والأنواع القياسية فقط (REP-002).
- العقد: `<aggregate>_repository.py` في `domain/repositories/` مع ملف أخطائه `user_repository_errors.py`؛ التنفيذ: `django_<aggregate>_repository.py` في `infrastructure/persistence/repositories/`.
- كل عملية تحمل الغرض الدلالي في اسمها (get_by_id/get_by_email/exists_by_email) — لا generic (get/list/save_all).

### 4) المثال التوضيحي من الخطة

`GovernmentServiceRepository` (بأسلوب Protocol: get_by_id/save/remove) — **مثال توضيحي فقط وليس كوداً معتمداً**؛ أنواع كائنات المجال الفعلية وسلوك remove تعتمد عند تصميم وحدة government_service_design بمتطلباتها (D-32).

## الاعتماديات

- [REP-002](repository-contract-standards.md) — معايير العقود.
- [REP-008](crud-semantics-specification.md) — دلالات العمليات.
- ADR-1076-001 (الموقع: طبقة المجال — C-19) · ADR-1076-003 (تصميم الواجهة).

## معايير القبول

- AC-02: موقع العقود محدد بقرار موحد.
- AC-20: لا افتراضات غير معتمدة (المثال التوضيحي موسوم صراحة).

## المراجع

1. خطة MVB-PH10.7.6 (§3.1 موقع العقد · §3.3 العقد التوضيحي).
2. [repository-decisions](../repository/repository-decisions.md) — C-19 · D-32.
3. المرجع: `domain/repositories/user_repository.py` + `user_repository_errors.py`.
