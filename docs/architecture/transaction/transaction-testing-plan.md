| **عنوان الوثيقة** | خطة اختبار المعاملات (Transaction Testing Plan) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-018 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

تثبيت فئات اختبار المعاملات الأربع — الذرية وSavepoints والعزل والتزامن والآثار الخارجية — وقاعدتي PostgreSQL وTransactionTestCase.

## النطاق

- **يشمل:** الفئات الأربع بسيناريوهاتها · قاعدة PostgreSQL · قاعدة TransactionTestCase.
- **لا يشمل:** اختبارات معاملات جديدة الآن (لا معاملات متعددة قائمة §23) — المرجع مفحوص 22.

## التفاصيل التقنية

### 1) الفئات الأربع

**Atomicity Tests:** نجاح جميع العمليات · فشل عملية داخل معاملة · التأكد من Rollback · التأكد من عدم وجود بيانات جزئية · **Savepoint Tests:** نجاح العملية الداخلية · فشلها · استمرار أو إلغاء الخارجية حسب السياسة · **Isolation & Concurrency Tests:** تحديثات متزامنة · منع التحديث المفقود · سلوك الأقفال · سيناريوهات Deadlock · Serialization Failures · **External Side Effect Tests:** Callback after Commit · **No Callback after Rollback** · Outbox Persistence · Duplicate Delivery Handling · Retry Behavior (حرفياً §16.1..16.4).

### 2) قاعدة PostgreSQL

**إجراء اختبارات Transaction المهمة باستخدام PostgreSQL** (حرفياً §16.5 — اتساق C-15: لا SQLite بديلاً لخصائص التزامن والأقفال).

### 3) قاعدة TransactionTestCase

**بعض أنماط Django TestCase تستخدم Transactions لأغراض العزل — ينبغي اختيار TransactionTestCase أو آلية مكافئة عندما يتطلب الاختبار سلوك Commit/Rollback حقيقياً** (حرفياً §16.5) — اختبارات الذرية الحقيقية لا تعمل تحت عزل TestCase المعتمد على التراجع؛ الاختبارات الفعلية تتفعل مع أول معاملة متعددة الكتابات (D-34) والفئات المعمارية مفروضة قائمة (layers = 0).

## الاعتماديات

- [MAP-016](../mapper/mapper-testing-specification.md) — الفئات المعمارية القائمة.
- [MIG-017](../migration/migration-testing-plan.md) — قاعدة PostgreSQL المرافقة.
- ADR-1078-018 · C-15 · D-34.

## معايير القبول

- AC-18: استراتيجية اختبار المعاملات مكتملة (الفئات الأربع + القاعدتان).
- AC-21: المرجع مفحوص — pytest 22 كما هي (§23).

## المراجع

1. خطة MVB-PH10.7.8 (§16 استراتيجية الاختبار).
2. [repository-decisions](../repository/repository-decisions.md) — C-15 · D-34.
3. المرجع: `apps/backend/tests/` — نمط pytest.mark.django_db القائم.
