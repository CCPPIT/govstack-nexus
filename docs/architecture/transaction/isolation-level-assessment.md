| **عنوان الوثيقة** | تقييم مستويات العزل (Isolation Level Assessment) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-006 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

تقييم مستويات عزل PostgreSQL الأربعة — والتوصية المبدئية READ COMMITTED — وفهم الشذوذات الخمسة بلا افتراض أن العزل وحده يحل التزامن.

## النطاق

- **يشمل:** المستويات الأربعة · التوصية المبدئية · الشذوذات الخمسة.
- **لا يشمل:** اعتماداً شاملاً قبل تحليل كل Use Case (حرفياً) · تغيير إعدادات (§23).

## التفاصيل التقنية

### 1) المستويات الأربعة في PostgreSQL

| المستوى | الوصف |
|---|---|
| Read Uncommitted | في PostgreSQL يعامل عملياً مثل Read Committed |
| Read Committed | كل Statement يرى البيانات المعتمدة قبل بداية تنفيذه |
| Repeatable Read | Snapshot ثابتة للمعاملات وفق قواعد PostgreSQL |
| Serializable | أقوى عزل — قد يتطلب إعادة المحاولة عند Serialization Failure |

### 2) التوصية المبدئية

دراسة **PostgreSQL READ COMMITTED كخيار افتراضي** لأنه مستوى العزل الافتراضي في PostgreSQL — **لكن لا يُعتمد كقرار شامل قبل تحليل كل Business Use Case** (حرفياً §8.3)؛ الحماية الإضافية عند الحاجة: **Explicit Locking** · **Optimistic Concurrency** · **Constraints** · **Serializable Transactions عند الحاجة** — اتساق ADR-1078-006/007/008.

### 3) الشذوذات الخمسة

فهم: **Dirty Read** · **Non-Repeatable Read** · **Phantom Read** · **Lost Update** · **Write Skew** — و**اختبار السيناريوهات المهمة بدلاً من افتراض أن اختيار Isolation Level وحده يحل جميع مشكلات التزامن** (حرفياً §8.4 — القياس لا الافتراض).

## الاعتماديات

- [PG-004](../postgresql/connectivity-specification.md) — أساس الاتصال بقاعدة PostgreSQL.
- [TX-007/008](optimistic-concurrency-specification.md) — أدوات الحماية الإضافية.
- ADR-1078-006 · ADR-1078-018.

## معايير القبول

- AC-06: تقييم مستويات العزل مكتمل (الأربعة + التوصية + الشذوذات).
- AC-21: لا تغيير عزل فعلي الآن (§23 — الافتراضي القائم كما هو).

## المراجع

1. خطة MVB-PH10.7.8 (§8 مستويات العزل).
2. [repository-decisions](../repository/repository-decisions.md) — C-21 · D-34.
3. [TX-018](transaction-testing-plan.md) — اختبار السيناريوهات المتزامنة.
