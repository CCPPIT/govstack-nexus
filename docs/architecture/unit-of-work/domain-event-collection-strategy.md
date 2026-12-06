| **عنوان الوثيقة** | استراتيجية جمع أحداث المجال (Domain Event Collection Strategy) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-011 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تثبيت تنسيق جمع أحداث المجال — الفصل الرباعي — وحدود مسؤولية UoW (جامعة لا ناقلة أحداث).

## النطاق

- **يشمل:** الفصل الرباعي · أمثلة الأحداث المرجعية · حدود المسؤولية.
- **لا يشمل:** Event Bus/Message Broker (محظور حرفياً §11.2) · تنفيذ (D-35).

## التفاصيل التقنية

### 1) الفصل الرباعي

التمييز الإلزامي بين: **Domain Event Generation** (الإنتاج داخل المجال) · **Domain Event Collection** (الجمع) · **Event Persistence** (الاستمرارية) · **Event Publication** (النشر) (حرفياً §11.1) — اتساق حرفي مع TX-015 (الفصل الثلاثي المعتمد ب10.7.8 + الاستمرارية ADR-1074-014).

### 2) أمثلة الأحداث المرجعية

من الخطة: **GovernmentServiceSubmitted** · **BuildingBlockAdded** · **ComplianceAssessmentCompleted** · **DeploymentApproved** — أمثلة توضيحية للنطاق المستقبلي؛ المرجع الحالي: `UserRegistered` يُنتج في المجال ويُجمع بcollect_events في الـHandler (نمط 10.6 القائم).

### 3) حدود مسؤولية UoW

**يمكن دراسة جعل Unit of Work مسؤولة عن جمع الأحداث الناتجة عن Aggregates المشاركة في العملية — لكن لا ينبغي تحويلها إلى Event Bus أو Message Broker** (حرفياً §11.2) — الجمع داخل حدود الوحدة، والنشر بعد الـCommit حصراً وفق درجة الضمان (TX-012/013) — anti-pattern §17: نشر قبل Commit محظور.

## الاعتماديات

- [TX-015](../transaction/transactional-domain-events-specification.md) — الفصل الثلاثي والقاعدة الحاكمة.
- [UOW-012](transactional-outbox-integration-assessment.md) — استمرارية الموثوقة.
- ADR-1079-010 · ADR-1078-015.

## معايير القبول

- AC-10: استراتيجية جمع الأحداث واضحة (الرباعي + الحدود).
- AC-19: لا ناشر فعال (§22 — المرجع يجمع لا ينشر).

## المراجع

1. خطة MVB-PH10.7.9 (§11 تنسيق أحداث المجال).
2. [repository-decisions](../repository/repository-decisions.md) — C-22 · D-20 · D-35.
3. المرجع: `collect_events()` في register_user.py + `domain/events/user_events.py`.
