| **عنوان الوثيقة** | سجل قرارات معمارية Unit of Work (UoW ADR Register — MVB-PH10.7.9) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-018 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

خريطة سلسلة القرارات ADR-1079-001..016 المرافقة لهندسة Unit of Work — مواضعها ووثائقها المرتبطة وحالة اعتمادها الموحدة.

## النطاق

- **يشمل:** جدول السلسلة الستة عشر · الربط بالسجلات C-22/D-35 · بوابة §23.
- **لا يشمل:** نصوص القرارات (في `docs/decisions/`) · قرارات خارج السلسلة.

## التفاصيل التقنية

| ADR | القرار | الوثيقة المرتبطة |
|---|---|---|
| ADR-1079-001 | Unit of Work Architectural Position | UOW-001 |
| ADR-1079-002 | Unit of Work Contract Location | UOW-002 |
| ADR-1079-003 | Unit of Work Lifecycle | UOW-003 |
| ADR-1079-004 | Commit & Rollback Ownership | UOW-004/010 |
| ADR-1079-005 | Repository Coordination Strategy | UOW-005 |
| ADR-1079-006 | Django Atomic Integration | UOW-006 |
| ADR-1079-007 | Repository Registration Strategy | UOW-007 |
| ADR-1079-008 | Change Tracking Strategy | UOW-008 |
| ADR-1079-009 | Identity Map Strategy | UOW-009 |
| ADR-1079-010 | Domain Event Collection | UOW-011 |
| ADR-1079-011 | Outbox Integration | UOW-012 |
| ADR-1079-012 | Cross-Context Coordination | UOW-013 |
| ADR-1079-013 | Idempotency Responsibility | UOW-014 |
| ADR-1079-014 | Unit of Work Scope & Isolation | UOW-015 |
| ADR-1079-015 | Unit of Work Testing Strategy | UOW-016 |
| ADR-1079-016 | Resource Lifecycle & Performance | UOW-017 |

كل القرارات أعلاه **مقترحات بانتظار المراجعة والاعتماد** (حرفياً §18) — الحالة الموحدة: Proposed — Pending Approval (بوابة §23)؛ التسويات المرافقة: **C-22** (Option A يبقى الافتراض — التخصيص Option C بقرار ADR عند أول حالة متعددة التجمعات — Explicit Persistence وIdentity Map مؤجلة) و**D-35** (تأجيل حزمة unit_of_work/ الفعلية لمسار الترقية المعلن).

## الاعتماديات

- [repository-decisions](../repository/repository-decisions.md) — سجل التسويات والمؤجلانات.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-18: ADRs الستة عشر مصوغة ومراجعة قيد الاعتماد.
- AC-20: موافقة صريحة قبل التنفيذ (بوابة §23).

## المراجع

1. خطة MVB-PH10.7.9 (§18 سجل القرارات · §23 بوابة الإكمال).
2. [ADR-1071-008](../../decisions/ADR-1071-008-unit-of-work.md) — قرار Option A القائم ومسار الترقية.
3. [DOC-09](../infrastructure/unit-of-work-decision.md) — الوثيقة التفصيلية للقرار القائم.
