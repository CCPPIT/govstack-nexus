# مواصفة عقود المستودعات (Repository Contracts)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | عقود المستودعات وسياسة الاستخدام — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-12 |
| **الخرج المرتبط** | DA-012 — Repository Contracts |
| **الإصدار / الحالة** | 1.0 — Proposed (مطابق للتنفيذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد قواعد عقود المستودعات: الملكية، الأسماء، نطاق العمليات، وسياسة Repository مقابل Query مخصصة — بلا مستودعات Generic ميكانيكية.

## النطاق

- **يشمل:** قواعد العقد، النموذج المنفذ، سياسة القراءة.
- **لا يشمل:** تنفيذات Django ORM (المرحلة 10.7 — Infrastructure & Persistence).

## التفاصيل التقنية

### 1) القواعد المعتمدة

1. **المجال يعرّف العقد عند الحاجة** — ABC نقي في domain/repositories لا يستهلك Django (النموذج: UserRepository بأربع عمليات).
2. العقد يتعامل **بالجذور والـ VOs** (User/EmailAddress) لا بمعرفات خاماً بلا داعٍ.
3. كل عملية تعرف استثناء غيابها الدقيق (get_by_email → UserNotFoundError المفهرس).
4. **لا Generic Repository لكل جدول تلقائياً** (§9 حرفياً) — الواجهة تعكس احتياجات Domain الحقيقية فقط؛ أي عملية مستقبلية تدخل العقد بمبرر حالة استخدام.
5. Infrastructure تنفذ العقد بـ Django ORM — Domain لا يعرف QuerySet إطلاقاً (منفذ آلياً).
6. لا مستودعات لكائنات داخل التجمعة — جذر التجمعة حصراً (DOC-07 قاعدة 7).

### 2) النموذج المنفذ المرجعي

```
UserRepository (ABC — domain/repositories/user_repository.py)
├── add(user)                      # حفظ جديد
├── get_by_id(UUID) -> User        # جلب أو UserNotFoundError
├── get_by_email(EmailAddress)     # جلب بالبريد (VO لا نص خام)
└── exists_by_email(EmailAddress)  # فحص التفرد
```

### 3) سياسة Repository مقابل Query مخصصة (§9 الأخيرة)

العمليات الكتابية ومسارات القراءة بالهوية: عبر المستودع. قوائم البحث/الإحصاءات المعقدة المستقبلية: Query مخصصة في طبقة قراءة (دون تخطي العقد للمكتبات) — القرار لكل حالة موثق في وحدة أصحابها.

## الاعتماديات

- [command-query-contracts.md](command-query-contracts.md) · [transaction-strategy.md](transaction-strategy.md).
- [../backend/ddd-module-standards.md](../backend/ddd-module-standards.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تعريف Repository Contracts Strategy | القواعد الست + النموذج + سياسة القراءة |

## المراجع

1. خطة MVB-PH10.6 (§9).
2. [../../../apps/backend/modules/identity_access/domain/repositories/user_repository.py](../../../apps/backend/modules/identity_access/domain/repositories/user_repository.py).
