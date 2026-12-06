| **عنوان الوثيقة** | مواصفة الاعتماد والتراجع (Commit & Rollback Specification) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-004 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

تثبيت دلالات Commit وRollback — أسباب التراجع الخمسة وتدفق الفشل وقاعدة الاستثناءات الحارجة حول الحدود.

## النطاق

- **يشمل:** دلالة Commit · أسباب Rollback الخمسة · تدفق الفشل · قاعدة الاستثناءات الحاسمة.
- **لا يشمل:** تنفيذ فعلي (D-34) · Savepoints التفصيلي (TX-005).

## التفاصيل التقنية

### 1) دلالة Commit

Commit يعني **اعتماد التغييرات داخل المعاملة** — و**لا يحدث Commit قبل التأكد من نجاح العمليات المطلوبة** (حرفياً §6.1) — التحقق المجالي قبل الحد والتحقق البنيوي داخله (نمط المرجع).

### 2) أسباب Rollback الخمسة

**Domain Validation Failure** (فشل تحقق مجال) · **Database Constraint Violation** (إخلال قيد) · **Unexpected Application Exception** (استثناء غير متوقع) · **Concurrency Conflict** (تعارض تزامن) · **Persistence Failure** (فشل استمرارية) — والتراجع عن التغييرات غير المعتمدة حصراً.

### 3) تدفق الفشل

BEGIN → Execute Operations → Any Failure? → **NO: COMMIT** / **YES: ROLLBACK → Error Translation → Application Response** — الترجمة وفق جدول REP-013 (لا ORM خام للمستخدم) والتفريق المجالي/البنية (422≠500).

### 4) قاعدة الاستثناءات الحاسمة

**تجنب التعامل غير الصحيح مع Database Exceptions داخل atomic()** — بعد Database Error قد تصبح المعاملة **غير صالحة لمتابعة الاستعلامات** قبل التراجع للحدود المناسبة؛ **تنظيم معالجة الاستثناءات حول Transaction Boundary واستخدام Savepoints عند الحاجة** (حرفياً §6.4) — لا ابتلاع استثناء ثم متابعة نفس المعاملة (anti-pattern §18).

## الاعتماديات

- [REP-013](../repository-implementation/persistence-error-translation-specification.md) — ترجمة الأخطاء.
- [TX-005](nested-transaction-strategy.md) — Savepoints للفشل الجزئي.
- ADR-1078-004 · ADR-1078-005.

## معايير القبول

- AC-04: دلالات Commit/Rollback محددة (الأسباب الخمسة + التدفق + القاعدة).
- AC-21: لا معاملات فعلية تُراجع الآن (§23).

## المراجع

1. خطة MVB-PH10.7.8 (§6 هندسة Commit وRollback).
2. [repository-decisions](../repository/repository-decisions.md) — C-21 · D-34.
3. [TX-018](transaction-testing-plan.md) — اختبارات الذرية والتراجع.
