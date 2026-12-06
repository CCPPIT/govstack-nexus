| **عنوان الوثيقة** | سجل قرارات معمارية المعاملات (Transaction ADR Register — MVB-PH10.7.8) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-020 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

خريطة سلسلة القرارات ADR-1078-001..019 المرافقة لهندسة المعاملات — مواضعها ووثائقها المرتبطة وحالة اعتمادها الموحدة.

## النطاق

- **يشمل:** جدول السلسلة التسعة عشر · الربط بالسجلات C-21/D-34 · بوابة §24.
- **لا يشمل:** نصوص القرارات (في `docs/decisions/`) · قرارات خارج السلسلة.

## التفاصيل التقنية

| ADR | القرار | الوثيقة المرتبطة |
|---|---|---|
| ADR-1078-001 | Transaction Management Architecture | TX-001 |
| ADR-1078-002 | Transaction Boundary Ownership | TX-002 |
| ADR-1078-003 | Django Atomic Transaction Strategy | TX-003 |
| ADR-1078-004 | Commit & Rollback Policy | TX-004 |
| ADR-1078-005 | Nested Transactions & Savepoints | TX-005 |
| ADR-1078-006 | PostgreSQL Isolation Level | TX-006 |
| ADR-1078-007 | Optimistic Concurrency Strategy | TX-007 |
| ADR-1078-008 | Pessimistic Locking Strategy | TX-008 |
| ADR-1078-009 | Deadlock Prevention & Recovery | TX-009 |
| ADR-1078-010 | Retry & Backoff Policy | TX-010 |
| ADR-1078-011 | External Side Effects Management | TX-011 |
| ADR-1078-012 | On-Commit Callback Policy | TX-012 |
| ADR-1078-013 | Transactional Outbox Strategy | TX-013 |
| ADR-1078-014 | Distributed Workflow / Saga Strategy | TX-014 |
| ADR-1078-015 | Transactional Domain Events | TX-015 |
| ADR-1078-016 | Transaction Security | TX-016 |
| ADR-1078-017 | Transaction Performance Monitoring | TX-017 |
| ADR-1078-018 | Transaction Testing Strategy | TX-018 |
| ADR-1078-019 | Transaction Observability | TX-019 |

كل القرارات أعلاه **مقترحات بانتظار المراجعة والاعتماد** (حرفياً §19) — الحالة الموحدة: Proposed — Pending Approval (بوابة §24)؛ التسويات المرافقة: **C-21** (atomic بحدود حالة الاستخدام — اتساق ADR-1073-011/ADR-1071-008 — لا إطار مخصص قبل إثبات الحاجة) و**D-34** (تأجيل بنية المعاملات الفعلية — مُنسق/Outbox/Broker/Saga — لأول Use Case متعدد الكتابات أو أول نشر معتمد).

## الاعتماديات

- [repository-decisions](../repository/repository-decisions.md) — سجل التسويات والمؤجلانات.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-20: ADRs التسعة عشر مصوغة ومراجعة قيد الاعتماد.
- AC-22: موافقة صريحة قبل التنفيذ (بوابة §24).

## المراجع

1. خطة MVB-PH10.7.8 (§19 سجل القرارات · §24 بوابة الإكمال).
2. [ADR-1073-011](../../decisions/ADR-1073-011-transaction-boundary-strategy.md) — الخيار A المعتمد سلفاً.
3. [ADR-1071-008](../../decisions/README.md) — قرار UoW المرافق (Option A).
