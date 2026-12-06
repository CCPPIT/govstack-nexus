| **عنوان الوثيقة** | تقييم نمط الصندوق الصادر المعاملي (Transactional Outbox Assessment) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-013 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

تقييم Transactional Outbox Pattern — متى يلزم وكيف يعمل — بمبدأ الحاجة الفعلية لا التعميم.

## النطاق

- **يشمل:** التدفق المرجعي · مبدأ الحاجة · الربط بالقرار المؤجل D-20.
- **لا يشمل:** إنشاء Outbox Tables فعلياً (§23 حرفياً — D-34) · Message Broker (§23).

## التفاصيل التقنية

### 1) التدفق المرجعي

Application Use Case → BEGIN TRANSACTION → **Save Data + Save Outbox** (في نفس المعاملة) → COMMIT → Outbox Dispatcher → External Message/API → Delivery Status Update (حرفياً §11.4) — الحدث يُحفظ ذرياً مع البيانات فلا فجوة "أرسل ولم يعتمد".

### 2) مبدأ الحاجة

**تقييم Outbox وفق الحاجة الفعلية وعدم افتراض أنه مطلوب لكل عملية** (حرفياً §11.4) — يلزم عند أول حدث يتطلب ضمان تسليم يفوق on_commit (TX-012 §3)؛ اتساق حرفي مع القرار القائم: **D-20 — Transactional Outbox عند أول نشر بالتزامن مع الحفظ (ADR-1074-014)** وسجل الأحداث القائم (10.6: الأحداث تتراكم وتنشر عبر Outbox في مرحلة لاحقة — تعليق المرجع `collect_events`).

### 3) شروط التفعيل

أول Use Case ينشر أحداثاً عابرة للسياقات أو يستدعي خدمات خارجية بضمان — يعتمد: جدول Outbox (ببوابة مخطط PM/ADR-1074-014) · Dispatcher بمعدل معين · معالجة الإرسال المكرر (Idempotency المستهلك) · Delivery Status — في subphase تنفيذ معتمدة (D-34).

## الاعتماديات

- [ADR-1074-014](../../decisions/ADR-1074-014-domain-event-persistence.md) — استمرارية الأحداث المعتمدة سلفاً.
- [TX-012](on-commit-callback-policy.md) — الدرجة الأدنى بالسلّم.
- ADR-1078-013 · D-20 · D-34.

## معايير القبول

- AC-13: نمط Outbox تم تقييمه (التدفق + مبدأ الحاجة + شروط التفعيل).
- AC-21: لا جداول Outbox ولا Broker الآن (§23 حرفياً).

## المراجع

1. خطة MVB-PH10.7.8 (§11.4 نمط Outbox).
2. [repository-decisions](../repository/repository-decisions.md) — D-20 · D-34.
3. [TX-015](transactional-domain-events-specification.md) — اتساق الأحداث مع الـCommit.
