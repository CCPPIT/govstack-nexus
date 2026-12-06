# استراتيجية إدارة المعاملات (Transaction Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية حدود المعاملات في البنية التحتية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-08 |
| **الخرج المرتبط** | ARD-008 — Transaction Strategy (ADR-1071-007) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد القرار: **Explicit Application Use Case Transaction Boundaries** — حدود صريحة لحالة الاستخدام، مع حسم موضع سؤال Audit (داخل المعاملة أم أحداث موثوقة).

## النطاق

- **يشمل:** القرار، التدفق المرجعي، سؤال Audit، القواعد الخمس.
- **لا يشمل:** تنفيذ Transaction Adapters (10.7.8).

## التفاصيل التقنية

### 1) القرار والتدفق المرجعي (§11)

```
Submit Compliance Assessment (حالة استخدام)
→ Begin Transaction (atomic في Adapter — لا Django في Domain)
→ Load Aggregate → Apply Domain Rules → Save Aggregate
→ [Audit?] → Commit
```

### 2) سؤال Audit داخل المعاملة أم أحداث (قرار §11 المطلوب)

القرار المعتمد: **حسب متطلبات الاتساق لكل حالة** — سجل تدقيق حرج مرتبط بحالة البيانات نفسها يدخل المعاملة (Atomicity مشتركة)؛ التدقيق "الإخطاري" الذي يتسامح مع تأخير يمر عبر الأحداث الموثوقة (Outbox عند اعتماده — D-20). القاعدة: يحدد لكل حالة استخدام تصلح للكتابة، في وثيقة الوحدة — لا افتراض عام صامت.

### 3) القواعد الخمس المعتمدة (§11)

1. لا معاملة مفتوحة أثناء استدعاء External APIs حصراً.
2. Atomic Operations عند الحاجة (تحديد صريح).
3. Retry Strategy محددة (متسقة مع 10.5 DOC-12).
4. Concurrency وفق طبيعة العملية (select_for_update/إصدارات — 10.7 §13).
5. **لا Django Dependencies داخل Domain** — المفروض آلياً.

## الاعتماديات

- [../domain/transaction-strategy.md](../domain/transaction-strategy.md) · [unit-of-work-decision.md](unit-of-work-decision.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Transaction Boundaries | القرار + التدفق + حسم Audit + القواعد الخمس |

## المراجع

1. خطة MVB-PH10.7.1 (§11).
2. [../../decisions/ADR-1071-007-transaction-management.md](../../decisions/ADR-1071-007-transaction-management.md).
