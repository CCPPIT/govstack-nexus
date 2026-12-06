# سجل قرارات محولات البنية الخارجية (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات محولات البنية الخارجية |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-023 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

خريطة سلسلة القرارات **ADR-10712-001..022** إلى وثائق EA وتسويات السجل — بوابة الاعتماد §29.

## النطاق

سجل خريطة — كل قرار بحالة **Proposed — Pending Approval (بوابة §29)** — لا قرار معتمد لمجرد وروده في وثيقة (§24 حرفياً).

## التفاصيل التقنية

### 1) خريطة القرارات

| القرار | الاسم | الوثيقة الحاملة |
|---|---|---|
| ADR-10712-001 | External Adapter Architecture | EA-001 |
| ADR-10712-002 | Ports & Adapters Strategy | EA-002 |
| ADR-10712-003 | Adapter Placement Strategy | EA-003 |
| ADR-10712-004 | Internal Port Contract Design | EA-004 |
| ADR-10712-005 | Provider Abstraction Strategy | EA-005 |
| ADR-10712-006 | Provider Selection Strategy | EA-006 |
| ADR-10712-007 | External API Client Architecture | EA-007 |
| ADR-10712-008 | Timeout Policy | EA-008 |
| ADR-10712-009 | Retry Policy | EA-009 |
| ADR-10712-010 | Circuit Breaker Assessment | EA-010 |
| ADR-10712-011 | Rate Limiting & Backpressure | EA-011 |
| ADR-10712-012 | Credential Management | EA-012 |
| ADR-10712-013 | External Error Translation | EA-013 |
| ADR-10712-014 | Schema Validation Strategy | EA-014 |
| ADR-10712-015 | GovStack Adapter Strategy | EA-015 |
| ADR-10712-016 | External Side Effect Strategy | EA-016 |
| ADR-10712-017 | Integration Observability | EA-017 |
| ADR-10712-018 | Adapter Testing Strategy | EA-018 |
| ADR-10712-019 | Integration Security Strategy | EA-019 |
| ADR-10712-020 | Provider Configuration & Lifecycle | EA-020 |
| ADR-10712-021 | External Dependency Governance | EA-021 |
| ADR-10712-022 | Failure Recovery Strategy | EA-022 |

### 2) تسويات السجل المرافقة

- **C-25** (استراتيجية التكامل الخارجي): عقود داخلية مستقرة لا تفاصيل مزودين — القواعد السبع §3.3 — التوافقية الثلاثية §7.3 — الجذر DOC-12/ADR-1071-011.
- **D-38** (تأجيل بنية التكامل الفعلي): §28 كامل — كل تكامل مستقبلي بنطاق معتمد ومراجعة أمنية خاصة-بالمزود (امتداد سلم D-29..D-37).

### 3) المرساة القائمة

السلسلة تبني على: **DOC-12** (معمارية Adapters الخارجية — ARD-012/ADR-1071-011 منذ 10.7.1) · **TX-005** (الانعكاس المزدوج) · **TX-010** (on_commit وحدّه) · **TX-012** (إعادة المحاولات) · **TX-013/TX-014** (Outbox/Saga) · **REP-013/REP-014** · **DI-011/DI-013/DI-017/DI-019** (Idempotency والأزواج والترجمة والاستعادة) · **QS-018/DI-020** (الملاحظة) · **D-21/D-27**.

## الاعتماديات

- كل وثائق [EA-001..022](.) — الوثائق الحاملة.
- [../../decisions/README.md](../../decisions/README.md) — فهرس القرارات.

## معايير القبول

- AC-24: القرارات مراجعة وحالات اعتمادها مسجلة (22 قراراً بحالة Proposed — بوابة §29).
- كل معرف ADR-10712 مذكور في وثائق EA يحل لملف موجود (فحص آلي).

## المراجع

1. مواصفة المرحلة 10.7.12 (§24).
2. [repository-decisions.md](../repository/repository-decisions.md) — C-25/D-38.
