| **عنوان الوثيقة** | حزمة قرارات معمارية المستودعات (ADR Package — MVB-PH10.7.6) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-018 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

خريطة سلسلة القرارات ADR-1076-001..015 المرافقة لهندسة المستودعات — مواضعها ووثائقها المرتبطة وحالة اعتمادها الموحدة.

## النطاق

- **يشمل:** جدول السلسلة الخمستاشر · الربط بالسجلات C-19/D-32 · بوابة §24.
- **لا يشمل:** نصوص القرارات (في `docs/decisions/`) · قرارات خارج السلسلة.

## التفاصيل التقنية

| ADR | القرار | الوثيقة المرتبطة |
|---|---|---|
| ADR-1076-001 | Repository Contract Location (طبقة المجال للتجمعات — C-19) | REP-002/003 |
| ADR-1076-002 | Aggregate Repository Boundaries | REP-004 |
| ADR-1076-003 | Repository Interface Design (ABC الموحد — المرجع) | REP-003 |
| ADR-1076-004 | Django ORM Adapter Strategy | REP-005 |
| ADR-1076-005 | Save Semantics (جزئي · بلا upsert) | REP-008 |
| ADR-1076-006 | Delete & Archiving Strategy (حاكمي-قانوني) | REP-008 |
| ADR-1076-007 | Aggregate Loading Strategy | REP-007 |
| ADR-1076-008 | Read Query Separation (CQRS خفيف — D-21) | REP-009 |
| ADR-1076-009 | Transaction Ownership (طبقة التطبيق) | REP-010 |
| ADR-1076-010 | Concurrency Strategy (تفاؤلي افتراضياً عند الحاجة) | REP-011 |
| ADR-1076-011 | Cross-Context Data Access (IDs/عقود/أحداث) | REP-012 |
| ADR-1076-012 | Persistence Error Translation (الجدول الخمسي) | REP-013 |
| ADR-1076-013 | Pagination & Filtering (Whitelist) | REP-015 |
| ADR-1076-014 | Repository Testing Strategy (فئات + PG) | REP-017 |
| ADR-1076-015 | Idempotency Responsibility (حالة-استخدام حالة) | REP-014 |

كل القرارات أعلاه **مقترحات بانتظار المراجعة** — الحالة الموحدة: Proposed — Pending Approval (بوابة §24)؛ التسويات المرافقة: **C-19** (موقع العقود) و**D-32** (تفعيل المستودعات الجديدة عند أول subphase تنفيذ معتمدة).

## الاعتماديات

- [repository-decisions](../repository/repository-decisions.md) — سجل التسويات والمؤجلانات.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-19: ADRs الخمستاشر مصوغة ومراجعة قيد الاعتماد.
- AC-21: موافقة صريحة قبل أي تنفيذ (بوابة §24).

## المراجع

1. خطة MVB-PH10.7.6 (§19 سجل القرارات · §24 بوابة الإكمال).
2. [MAP-017](../mapper/adr-package.md) — حزمة 10.7.5 المرافقة.
3. [ADR-1075-001](../../decisions/ADR-1075-001-mapper-architectural-position.md) — الموضع المعماري للـ Mapper.
