| **عنوان الوثيقة** | تقييم تكامل Outbox المعاملي (Transactional Outbox Integration Assessment) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-012 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تقييم تكامل Outbox مع وحدة العمل — حفظ Outbox Records داخل المعاملة ذاتها — ومبدأ عدم النشر قبل الـCommit.

## النطاق

- **يشمل:** التدفق المرجعي · القاعدة الحاكمة · شروط التقييم.
- **لا يشمل:** جداول Outbox فعلياً (§22 حرفياً) — التقييم التفصيلي TX-013 المعتمد.

## التفاصيل التقنية

### 1) التدفق المرجعي

Aggregate Changes → UoW → (Save Data + Save Outbox) → COMMIT → Outbox Dispatcher → Event Delivery (حرفياً §11.3) — سجل الحدث يكتب ذرياً مع بيانات الأعمال داخل نفس وحدة العمل — لا فجوة "أرسل ولم يعتمد".

### 2) القاعدة الحاكمة

**لا يتم نشر الأحداث الخارجية قبل نجاح Commit — ويجب تقييم الحاجة إلى Outbox بالتنسيق مع ADRs الخاصة بـ Phase 10.7.8** (حرفياً §11.3) — اتساق تام: ADR-1078-013 (الاستراتيجية) وD-20 (التفعيل عند أول نشر بالتزامن) وADR-1074-014 (استمرارية الأحداث ببوابة المخطط).

### 3) مسؤولية الوحدة عند التفعيل

عند اعتماد Outbox: تضمين Outbox Records ضمن مسؤوليات Commit (UOW-010 §1 — بند ثالث حرفي) واختبارات الفئة الرابعة (UOW-016 §1 — Event Persistence · No Publication Before Commit · No Event Persistence After Rollback) — التفعيل ضمن مسار D-34/D-35 المعتمد.

## الاعتماديات

- [TX-013](../transaction/transactional-outbox-assessment.md) — التقييم الاستراتيجي المعتمد.
- [UOW-010](commit-rollback-coordination.md) — بند Commit الثالث.
- ADR-1079-011 · ADR-1078-013 · D-20.

## معايير القبول

- AC-11: تكامل Outbox تم تقييمه (التدفق + القاعدة + المسؤولية).
- AC-19: لا جداول Outbox (§22 حرفياً مثبت بالفحص).

## المراجع

1. خطة MVB-PH10.7.9 (§11.3 استمرارية الأحداث الموثوقة).
2. [repository-decisions](../repository/repository-decisions.md) — D-20 · D-34 · D-35.
3. المرجع: `ADR-1074-014-domain-event-persistence.md`.
