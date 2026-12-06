# سجل قرارات سلامة البيانات والتزامن (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات سلامة البيانات والتزامن |
| **معرف الوثيقة** | MVB-PH10.7.11-DI-022 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.11 |

## الغرض

خريطة سلسلة القرارات **ADR-10711-001..019** إلى وثائق DI وتسويات السجل — بوابة الاعتماد §27.

## النطاق

سجل خريطة — كل قرار بحالة **Proposed — Pending Approval (بوابة §27)** — لا قرار معتمد لمجرد وروده في وثيقة (§22 حرفياً).

## التفاصيل التقنية

### 1) خريطة القرارات

| القرار | الاسم | الوثيقة الحاملة |
|---|---|---|
| ADR-10711-001 | Data Integrity Architecture | DI-001 |
| ADR-10711-002 | Domain Invariant Enforcement | DI-002 |
| ADR-10711-003 | Database Constraint Strategy | DI-003 |
| ADR-10711-004 | Primary Key Strategy | DI-004 |
| ADR-10711-005 | Foreign Key & Referential Integrity | DI-005 |
| ADR-10711-006 | Unique Constraint Strategy | DI-006 |
| ADR-10711-007 | Check Constraint Strategy | DI-007 |
| ADR-10711-008 | Optimistic Locking Strategy | DI-008 |
| ADR-10711-009 | Pessimistic Locking Strategy | DI-009 |
| ADR-10711-010 | Race Condition Prevention | DI-010 |
| ADR-10711-011 | Idempotency Architecture | DI-011 |
| ADR-10711-012 | Transaction Isolation Strategy | DI-012 |
| ADR-10711-013 | Deadlock Prevention & Recovery | DI-013 |
| ADR-10711-014 | State Transition Integrity | DI-014 |
| ADR-10711-015 | Deletion & Retention Strategy | DI-015 |
| ADR-10711-016 | Auditability & Change History | DI-016 |
| ADR-10711-017 | Persistence Error Translation | DI-017 |
| ADR-10711-018 | Concurrency Testing Strategy | DI-018/DI-019 |
| ADR-10711-019 | Retry & Recovery Strategy | DI-013/DI-017 |

### 2) تسويات السجل المرافقة

- **C-24** (استراتيجية سلامة البيانات والتزامن): الدفاع في العمق الخمسي · القاعدة الحد الأخير · المجال لا يُستبدل · حدود اتساق صريحة — اتساق C-21/TX-002.
- **D-37** (تأجيل بنية السلامة والتزامن الفعلية): §26 — الأعمدة والأقفال والمفاتيح وجداول Audit والقيود عند أول حالة معتمدة (امتداد سلم D-29..D-36).

### 3) المرساة القائمة

السلسلة تبني على: **TX-006** (العزل) · **TX-009/TX-010** (القفلان) · **TX-011/TX-012** (الأزواج وإعادة المحاولات) · **TX-014** (أمن المعاملات والتدقيق) · **TX-018/ADR-1078-018** (اختبار PostgreSQL/TransactionTestCase) · **PM-009/010/012/013/014** (PK · القيود · التدقيق · الاحتفاظ · التزامن-الإصدارات) · **REP-013/REP-014** (الترجمة وIdempotency) · **C-15** (PostgreSQL للمهم).

## الاعتماديات

- كل وثائق [DI-001..021](.) — الوثائق الحاملة.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-24: القرارات مراجعة وحالات اعتمادها مسجلة (19 قراراً بحالة Proposed — بوابة §27).
- كل معرف ADR-10711 مذكور في وثائق DI يحل لملف موجود (فحص آلي).

## المراجع

1. مواصفة المرحلة 10.7.11 (§22).
2. [repository-decisions.md](../repository/repository-decisions.md) — C-24/D-37.
