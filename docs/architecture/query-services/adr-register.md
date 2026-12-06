# سجل قرارات خدمات الاستعلام (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات خدمات الاستعلام |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-020 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

خريطة سلسلة القرارات **ADR-10710-001..019** إلى وثائق QS وتسويات السجل — بوابة الاعتماد §26.

## النطاق

سجل خريطة — كل قرار بحالة **Proposed — Pending Approval (بوابة §26)** — لا قرار معتمد لمجرد وروده في وثيقة (§21 حرفياً).

## التفاصيل التقنية

### 1) خريطة القرارات

| القرار | الاسم | الوثيقة الحاملة |
|---|---|---|
| ADR-10710-001 | Query Services Architectural Position | QS-001 |
| ADR-10710-002 | Read vs Write Separation | QS-002 |
| ADR-10710-003 | CQRS-Lite Strategy | QS-003 |
| ADR-10710-004 | Read Model Strategy | QS-004 |
| ADR-10710-005 | Query Contract Design | QS-005 |
| ADR-10710-006 | DTO and Projection Strategy | QS-006 |
| ADR-10710-007 | Django ORM Optimization Standards | QS-007 |
| ADR-10710-008 | N+1 Prevention Strategy | QS-008 |
| ADR-10710-009 | Filtering Architecture | QS-009 |
| ADR-10710-010 | Sorting Architecture | QS-010 |
| ADR-10710-011 | Pagination Strategy | QS-011 |
| ADR-10710-012 | Search Query Strategy | QS-012 |
| ADR-10710-013 | Tenant-Aware Query Strategy | QS-013 |
| ADR-10710-014 | Read Consistency Strategy | QS-014 |
| ADR-10710-015 | Caching Strategy | QS-015 |
| ADR-10710-016 | Reporting Query Strategy | QS-016 |
| ADR-10710-017 | Index and Execution Plan Review | QS-017 |
| ADR-10710-018 | Query Observability Strategy | QS-018 |
| ADR-10710-019 | Query Testing Strategy | QS-019 |

### 2) تسويات السجل المرافقة

- **C-23** (استراتيجية CQRS-Lite): فصل مفاهيمي Command/Query — قاعدة PostgreSQL مشتركة — رفض الستة (قواعد منفصلة · Event Sourcing · Brokers · بنية موزعة · خدمات قراءة منفصلة · Materialized Views إلزامية) — اتساق REP-009/ADR-1076-008/D-21.
- **D-36** (تأجيل حزم خدمات الاستعلام والنقاط القرائية والكاش والبحث): §25 — التفعيل عند أول حالة قراءة معتمدة وفق D-32 (امتداد سلم D-29..D-35).

### 3) المرساة القائمة

السلسلة تبني على: **ADR-1076-008/REP-009** (فصل القراءة — الجذر المعلن) · **C-19/ADR-1076-001** (موقع عقود القراءة) · **D-21** (لا بنية قبل حاجة) · **D-27** (جاهزية المستأجر) · **ORM-013** (قياس) · **TX-017/UOW-017** (مراقبة).

## الاعتماديات

- كل وثائق [QS-001..021](.) — الوثائق الحاملة.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-22: القرارات مراجعة وحالات اعتمادها مسجلة (19 قراراً بحالة Proposed — بوابة §26).
- كل معرف ADR-10710 مذكور في وثائق QS يحل لملف موجود (فحص آلي).

## المراجع

1. مواصفة المرحلة 10.7.10 (§21).
2. [repository-decisions.md](../repository/repository-decisions.md) — C-23/D-36.
