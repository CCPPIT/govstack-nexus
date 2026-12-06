| **عنوان الوثيقة** | تصميم دورة حياة Unit of Work (UoW Lifecycle Design) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-003 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تثبيت دورة حياة UoW الواضحة — مراحل النجاح الثمانية ومسار الفشل الخمسي — ومنع الاستخدام بعد الإغلاق.

## النطاق

- **يشمل:** المراحل الثمانية · مسار الفشل · المخطط المرجعي · قواعد الحالة.
- **لا يشمل:** تنفيذ فعلي (D-35) · ملكية Commit/Rollback (UOW-004).

## التفاصيل التقنية

### 1) مراحل النجاح الثمانية

Create Unit of Work → Initialize Repository Access → Execute Application Operations → Track Changes **عند الحاجة** → Validate Required Conditions → Commit → Publish/Dispatch Events **وفق استراتيجية موثوقة** → Close Unit of Work (حرفياً §4.1) — النشر بعد الـCommit حصراً (اتساق TX-015).

### 2) مسار الفشل الخمسي

Detect Failure → Rollback → **Discard Uncommitted Changes** → Translate Error (REP-013 — تصنيفي آمن) → Close Unit of Work (حرفياً) — لا متابعة وحدة في حالة غير صالحة (اتساق TX-004).

### 3) المخطط المرجعي وقواعد الحالة

CREATE → INITIALIZE → EXECUTE → TRACK → VALIDATION → (SUCCESS: COMMIT → POST-COMMIT / FAILURE: ROLLBACK → ERROR HANDLING) → CLOSE — قواعد الحالة: **منع الاستخدام بعد الإغلاق** · منع Commit المتكرر أو غير الصحيح (قرارات العقد §5.3) · العمر محدود بنطاق حالة الاستخدام (UOW-015 — لا Singleton ولا مشاركة بين Requests).

## الاعتماديات

- [TX-004](../transaction/commit-rollback-specification.md) — دلالات Commit/Rollback.
- [TX-015](../transaction/transactional-domain-events-specification.md) — النشر بعد الاعتماد.
- ADR-1079-003 · ADR-1079-004.

## معايير القبول

- AC-03: دورة الحياة محددة (الثمانية + الخمسي + قواعد الحالة).
- AC-19: لا دورة حياة منفذة فعلياً (§22).

## المراجع

1. خطة MVB-PH10.7.9 (§4 دورة الحياة).
2. [repository-decisions](../repository/repository-decisions.md) — C-22 · D-35.
3. [UOW-016](unit-of-work-testing-plan.md) — اختبارات Invalid Lifecycle Operations.
