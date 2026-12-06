| **عنوان الوثيقة** | سجل قرارات معمارية الترحيل (Migration ADR Register — MVB-PH10.7.7) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-021 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

خريطة سلسلة القرارات ADR-1077-001..018 المرافقة لهندسة الترحيل — مواضعها ووثائقها المرتبطة وحالة اعتمادها الموحدة.

## النطاق

- **يشمل:** جدول السلسلة الثمانية عشرة · الربط بالسجلات C-20/D-33 · بوابة §25.
- **لا يشمل:** نصوص القرارات (في `docs/decisions/`) · قرارات خارج السلسلة.

## التفاصيل التقنية

| ADR | القرار | الوثيقة المرتبطة |
|---|---|---|
| ADR-1077-001 | Django Migration Architecture (أنشطة منفصلة) | MIG-001/002 |
| ADR-1077-002 | Migration File Organization (C-20 — بنية الوحدة) | MIG-003 |
| ADR-1077-003 | Migration Naming Convention | MIG-004 |
| ADR-1077-004 | Migration Dependency Governance | MIG-006 |
| ADR-1077-005 | Schema Evolution Strategy | MIG-005 |
| ADR-1077-006 | Data Migration Strategy | MIG-007 |
| ADR-1077-007 | Historical Model Usage | MIG-008 |
| ADR-1077-008 | Reversible Migration Policy | MIG-009 |
| ADR-1077-009 | Destructive Migration Approval | MIG-010 |
| ADR-1077-010 | Expand–Migrate–Contract Strategy | MIG-011 |
| ADR-1077-011 | Zero-Downtime Migration Strategy | MIG-012 |
| ADR-1077-012 | Migration Risk Classification | MIG-013 |
| ADR-1077-013 | Environment Migration Workflow | MIG-015 |
| ADR-1077-014 | Production Execution Governance | MIG-016 |
| ADR-1077-015 | Migration Testing Strategy | MIG-017 |
| ADR-1077-016 | Migration Audit & Observability | MIG-018 |
| ADR-1077-017 | Backup & Recovery Requirements | MIG-019 |
| ADR-1077-018 | CI/CD Migration Validation | MIG-020 |

كل القرارات أعلاه **مقترحات بانتظار المراجعة والاعتماد** (حرفياً §20) — الحالة الموحدة: Proposed — Pending Approval (بوابة §25)؛ التسويات المرافقة: **C-20** (موقع ملفات الترحيل وفق بنية الوحدة) و**D-33** (تأجيل التوليد والتطبيق لأول subphase تنفيذ معتمدة).

## الاعتماديات

- [repository-decisions](../repository/repository-decisions.md) — سجل التسويات والمؤجلانات.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-21: ADRs الثمانية عشرة مصوغة ومراجعة قيد الاعتماد.
- AC-23: موافقة صريحة قبل أي تنفيذ (بوابة §25).

## المراجع

1. خطة MVB-PH10.7.7 (§20 سجل القرارات · §25 بوابة الإكمال).
2. [PG-008](../postgresql/migration-governance.md) — الحوكمة القائمة المرافقة.
3. [MIG-001](migration-architecture.md) — المبادئ الحوكمية.
