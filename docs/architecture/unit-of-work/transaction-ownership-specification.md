| **عنوان الوثيقة** | مواصفة ملكية المعاملة (Transaction Ownership Specification — UoW) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-004 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تثبيت منع ازدواج ملكية المعاملة بين UoW وRepository وApplication Service — التقسيم الرباعي المعتمد.

## النطاق

- **يشمل:** الحظر الرباعي · التقسيم الموصى به · اتساق القيود القائمة.
- **لا يشمل:** تنفيذ فعلي (D-35) · حدود الحالة الاستخدامية ذاتها (TX-002).

## التفاصيل التقنية

### 1) الحظر الرباعي

**لا يُسمح لكل من Unit of Work وRepository وApplication Service بإدارة Transactions مستقلة بصورة متضاربة** (حرفياً §7.3) — مالك واحد للححد لا ثلاثة متنافسون (anti-pattern §17: تكرار Transaction Ownership بين الطبقات).

### 2) التقسيم الموصى به

**Application Use Case يحدد حدود العمل** · **Unit of Work تنسق العملية** · **Django Infrastructure تنفذ Transaction** · **Repository ينفذ عمليات Persistence دون امتلاك Commit مستقل** (حرفياً §7.3) — اتساق بنيوي تام: TX-001 (القواعد السبع) · REP-010 (ملكية التطبيق) · ADR-1078-002/003 (حد حالة الاستخدام).

### 3) اتساق القيود القائمة

Option A الحالي: الحد بـatomic على مستوى حالة الاستخدام (C-21/ADR-1071-008) — وOption C عند التفعيل: UoW Adapter يلف نفس الحد بلا معاملة موازية (UOW-006) — في الحالتين مستودع بلا Commit مستقل ومجال بلا API معاملات.

## الاعتماديات

- [TX-001](../transaction/transaction-architecture-specification.md) — القواعد البنيوية السبع.
- [REP-010](../repository-implementation/transaction-ownership-specification.md) — ملكية الحد بالتطبيق.
- ADR-1079-004 · ADR-1079-006 · C-21.

## معايير القبول

- AC-04: ملكية Commit/Rollback واضحة (الحظر + التقسيم الرباعي).
- AC-19: لا تنازع ملكية فعلي (§22 — المرجع بلا معاملات متضاربة).

## المراجع

1. خطة MVB-PH10.7.9 (§7.3 منع ازدواج الملكية).
2. [repository-decisions](../repository/repository-decisions.md) — C-21 · C-22 · D-35.
3. المرجع: `ADR-1071-008` + `ADR-1073-011` (الخيار A الموحد).
