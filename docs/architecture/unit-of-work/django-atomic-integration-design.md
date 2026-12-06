| **عنوان الوثيقة** | تصميم التكامل مع Django Atomic (Django Atomic Integration Design) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-006 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تصميم تكامل UoW Adapter مع Django Transaction API — المكونات المقترحة والعلاقة الخماسية الواضحة — دون ازدواج ملكية.

## النطاق

- **يشمل:** الهيكلية المقترحة ووضعها · العلاقة الخماسية · قاعدة التنفيذ الوحيد.
- **لا يشمل:** إنشاء الحزمة (D-35 — §22) · قرار مكان الملفات النهائي (حرفياً §7.1).

## التفاصيل التقنية

### 1) الهيكلية المقترحة — وضعها الحقيقي

هيكلية الخطة §7.1 (infrastructure/persistence/unit_of_work/{contracts,django_unit_of_work,exceptions}.py بجوار repositories/mappers/models) **تنظيم مقترح وليس قراراً نهائياً بشأن مكان الملفات** (حرفياً) — ومواقعها المستقبلية تحسم وفق C-20 (بنية الوحدة المعتمدة) عند subphase التفعيل (D-35).

### 2) العلاقة الخماسية

وضوح إلزامي بين: **Unit of Work Lifecycle** · **Django Atomic Block** · **Repository Operations** · **Commit and Rollback** · **Post-Commit Callbacks** (حرفياً §7.2) — الـAdapter يلف transaction.atomic() فتتزامن دورة الحياة مع الكتلة الذرية حصراً (لا دورة UoW خارج atomic ولا العكس).

### 3) قاعدة التنفيذ الوحيد

**Application Use Case يحدد حدود العمل · Unit of Work تنسق · Django Infrastructure تنفذ Transaction · Repository بلا Commit مستقل** (حرفياً §7.3 — اتساق UOW-004) — الـAdapter التنفيذي الوحيد لتفاصيل atomic (اتساق DOC-14/10.6: atomic في Infrastructure/Adapter — المجال نقي).

## الاعتماديات

- [TX-003](../transaction/django-atomic-strategy.md) — الأدوات الأربعة وملكيتها.
- [C-20](../../architecture/repository/repository-decisions.md) — بنية الوحدة لمواقع الملفات.
- ADR-1079-006 · ADR-1079-007 · D-35.

## معايير القبول

- AC-06: تكامل Django Atomic موثق (الهيكلية + العلاقة الخماسية).
- AC-19: لا حزمة unit_of_work/ فعلية (§22 مثبت بالفحص).

## المراجع

1. خطة MVB-PH10.7.9 (§7 استراتيجية تنفيذ Django).
2. [repository-decisions](../repository/repository-decisions.md) — C-20 · C-22 · D-35.
3. المرجع: `unit-of-work-decision.md` (DOC-09) + `transaction-strategy.md` (DOC-14).
