| **عنوان الوثيقة** | مواصفة معمارية Unit of Work (UoW Architecture) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-001 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تصميم استراتيجية Unit of Work — تنسيق عمليات Persistence المتعددة ضمن حالة استخدام واحدة كوحدة عمل واحدة، مع تنسيق Commit/Rollback وفق حدود المعاملات المعتمدة، بلا تسريب بنية تحتية للمجال.

## النطاق

- **يشمل:** التعريف والمشكلة المرجعية · جدول المفاهيم · الموضع المعماري · قاعدة الاعتماديات.
- **لا يشمل:** إنشاء UoW Classes فعلية (§22 — D-35) · Outbox/Broker (تقييم UOW-012).

## التفاصيل التقنية

### 1) التعريف والمشكلة المرجعية

UoW **نمط معماري يتولى تنسيق مجموعة تغييرات البيانات المنتمية لعملية أعمال واحدة** — بدلاً من تحكم كل Repository بالـCommit منفصلاً — مثال الخطة: Use Case واحد يعبر Government Service Repository · Submission Repository · Audit Repository · Domain Event Persistence؛ **إذا حُفظ كل مستودع بمعاملة مستقلة فقد ينجح بعضها ويفشل بعضها بيانات جزئية** (حرفياً §1) — هنا أهمية UoW.

### 2) جدول المفاهيم

| المفهوم | المسؤولية |
|---|---|
| Repository | الوصول إلى Aggregate وحفظه |
| **Unit of Work** | تنسيق عدة عمليات Persistence |
| Transaction Manager | إدارة Transaction Lifecycle |
| Persistence Mapper | تحويل Domain Objects إلى سجلات |
| Application Handler | تنسيق Use Case |

**الفرق الأساسي:** Repository يتعامل مع Aggregate معين بينما UoW تنسق عمليات Persistence متعددة ضمن وحدة عمل واحدة (حرفياً §2.2).

### 3) الموضع المعماري وقاعدة الاعتماديات

PRESENTATION → APPLICATION (Use Case · Command Handler · **Unit of Work Contract**) → INFRASTRUCTURE (Django UoW → Repositories A/B/C → Transaction Manager → Persistence Mapper) → POSTGRESQL؛ **قاعدة الاعتماديات**: Application تعتمد على العقد · Infrastructure تنفذه · Repositories تستخدم بنية Persistence · **Domain لا يعتمد Django أو Transaction APIs** · **لا تمرير Django Connection أو ORM Objects إلى Domain** (حرفياً §3.2).

### 4) القرار الاستراتيجي المرجعي

Option A (Django atomic) الافتراض المعتمد سلفاً (ADR-1071-008/DOC-09) — والتخصيص Option C الهجين يُفعّل بقرار ADR عند أول حالة متعددة التجمعات المترابطة بالعقد المصمم هنا (**C-22**) — الترقية معلنة سلفاً لا مفاجئة.

## الاعتماديات

- [unit-of-work-decision (DOC-09)](../infrastructure/unit-of-work-decision.md) — قرار الخيارات الثلاثة القائم.
- [TX-001](../transaction/transaction-architecture-specification.md) — معمارية المعاملات (10.7.8).
- ADR-1079-001 · ADR-1071-008.

## معايير القبول

- AC-01: معمارية UoW موثقة (التعريف + المفاهيم + الموضع).
- AC-19: لا افتراضات غير معتمدة (§22 مثبت بالفحص — D-35).

## المراجع

1. خطة MVB-PH10.7.9 (§1 الهدف · §2 التعريف · §3 المعمارية).
2. [repository-decisions](../repository/repository-decisions.md) — C-19 · C-21 · C-22 · D-34 · D-35.
3. المرجع: `ADR-1071-008-unit-of-work.md` (Option A + مسار الترقية).
