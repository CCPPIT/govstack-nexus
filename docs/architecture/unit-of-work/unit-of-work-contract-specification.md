| **عنوان الوثيقة** | مواصفة عقد Unit of Work (UoW Contract Specification) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-002 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تصميم عقد Unit of Work — مبادئه الثمانية وموقعه المحسم وقرارات تصميمه السبعة — بأسلوب المرجع (ABC) وحدّي التسريب.

## النطاق

- **يشمل:** المبادئ الثمانية · الموقع المعتمد · المثال التوضيحي · قرارات التصميم السبعة.
- **لا يشمل:** كود فعلي (D-35) · دورة الحياة (UOW-003).

## التفاصيل التقنية

### 1) المبادئ الثمانية

العقد: **Technology Independent** · **Explicit** · **Testable** · **Minimal** · **Application-Oriented** · **Independent from Django ORM** · **Independent from PostgreSQL** · **Consistent with Transaction Management** (حرفياً §5.1).

### 2) الموقع المعتمد

**Application Layer** — لأن UoW عقد **تنسيق Use Case** لا مسؤولية تجمع مجالي — حسم متسق تماماً مع **C-19** (عقود القراءة التنسيقية تطبيقاً — ADR-1076-001) والمخطط المعماري (Unit of Work Contract داخل APPLICATION — §3.1)؛ نسخة موثوقة واحدة لا نسختان متعارضتان.

### 3) المثال التوضيحي والأسلوب

مثال الخطة §5.2 بأسلوب Protocol (`__enter__/__exit__/commit/rollback`) — **توضيحي وليس كوداً معتمداً** (حرفياً)؛ الأسلوب الموحد للعقود ABC كما في المرجع `UserRepository` وقرار ADR-1076-003؛ Context Manager أسلوب مرشح للتفعيل — **يعتمد مع قرار Commit الصريح/التلقائي عند الخروج وقت التفعيل** (حرفياً §5.2).

### 4) قرارات التصميم السبعة (التوصية الأولية)

حسم: خصائص Repositories داخل UoW أم حقن خارجها (UOW-007) · **Commit صريح في Application Use Case** (التوصية الأولية حرفياً) · **Rollback عند الفشل** · منع Commit المتكرر أو غير الصحيح وفق Lifecycle موثق (حرفياً §5.3) · التعامل مع الاستخدام المتكرر ومنع الاستخدام بعد الإغلاق (UOW-003 §3) — كل قرار يوثق وقت تفعيل Option C (D-35).

## الاعتماديات

- [REP-002](../repository-implementation/repository-contract-standards.md) — معايير العقود وقائمة التسريب.
- [TX-003](../transaction/django-atomic-strategy.md) — اتساق مع إدارة المعاملات (مبدأ الثامن).
- ADR-1079-002 · ADR-1079-003 · C-19 · C-22.

## معايير القبول

- AC-02: موقع العقد محدد (Application Layer — C-19).
- AC-19: المثال التوضيحي موسوم — لا كود معتمد (§22).

## المراجع

1. خطة MVB-PH10.7.9 (§5 تصميم العقد).
2. [repository-decisions](../repository/repository-decisions.md) — C-19 · C-22 · D-35.
3. المرجع: أسلوب العقود `domain/repositories/user_repository.py`.
